import hashlib
import contextlib
import datetime as dt
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / 'skills' / 'collect-model-api-docs'
sys.path.insert(0, str(SKILL / 'scripts'))
import collect


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.reg = {
            'vendors': {'example': 'Example'},
            'protocols': ['chat', 'anthropic', 'responses'], 'gaps': [],
            'sources': [{'source_id': 'example-chat', 'vendor': 'example',
                         'protocol': 'chat', 'page_id': 'reference',
                         'url': 'https://example.org/chat.md', 'format': 'markdown',
                         'required_markers': ['messages']}],
        }
        self.body = '# API\n\nmessages: array\n' + 'Official parameter description.\n' * 20

    def run_batch(self, name, body=None, error=None):
        response = ((self.body if body is None else body).encode(),
                    'https://example.org/chat.md', 200, {'Content-Type': 'text/markdown'})
        root = self.root / name
        with patch.object(collect, 'read_url', side_effect=error, return_value=response) as reader:
            manifest = collect.run(self.reg, root)
        self.assertEqual(json.loads((root / 'manifest.json').read_text()), manifest)
        return root, manifest, reader.call_count

    def test_v3_output_and_failure_do_not_reuse_previous_body(self):
        root, manifest, _ = self.run_batch('day1')
        self.assertEqual(manifest['schema_version'], '3.0')
        self.assertEqual(manifest['counts']['success'], 1)
        doc = manifest['documents'][0]
        self.assertEqual(doc['status'], 'success')
        body = (root / doc['path']).read_bytes()
        self.assertEqual(doc['sha256'], hashlib.sha256(body).hexdigest())
        self.assertEqual({str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()},
                         {'manifest.json', 'report.md', 'example/chat/reference.md'})
        self.assertTrue((root / 'example/anthropic').is_dir())
        self.assertTrue((root / 'example/responses').is_dir())
        failed_root, manifest, _ = self.run_batch('day2', error=TimeoutError('fixture timeout'))
        self.assertEqual(manifest['counts']['failed'], 1)
        self.assertIn('fixture timeout', manifest['documents'][0]['error'])
        self.assertFalse((failed_root / 'example/chat/reference.md').exists())
        self.assertEqual((root / doc['path']).read_bytes(), body)
        self.assertIn('fixture timeout', (failed_root / 'report.md').read_text())

    def test_common_source_fetched_once_and_warning_retained(self):
        self.reg['sources'].append(dict(self.reg['sources'][0], source_id='shared',
            protocol='common', page_id='guide', applies_to=['chat', 'anthropic', 'responses'],
            warning='Nested fields require review'))
        root, manifest, calls = self.run_batch('shared')
        self.assertEqual(calls, 2)
        shared = manifest['documents'][1]
        self.assertEqual(shared['applies_to'], ['chat', 'anthropic', 'responses'])
        self.assertEqual(shared['path'], 'example/common/guide.md')
        self.assertEqual(manifest['counts']['warnings'], 1)
        self.assertEqual(len(list(root.rglob('guide.md'))), 1)

    def test_existing_batch_is_not_overwritten(self):
        root, _, _ = self.run_batch('day1')
        previous = {str(p.relative_to(root)): p.read_bytes() for p in root.rglob('*') if p.is_file()}
        with self.assertRaises(FileExistsError):
            self.run_batch('day1', body=self.body + 'changed')
        self.assertEqual(previous, {str(p.relative_to(root)): p.read_bytes()
                                   for p in root.rglob('*') if p.is_file()})

    def test_duplicate_output_rejected_before_creating_batch(self):
        self.reg['sources'].append(dict(self.reg['sources'][0], source_id='duplicate-path'))
        with self.assertRaisesRegex(ValueError, 'Duplicate output path'):
            self.run_batch('invalid')
        self.assertFalse((self.root / 'invalid').exists())

    def test_common_source_requires_valid_protocol_scope(self):
        self.reg['sources'][0]['protocol'] = 'common'
        for applies in (None, [], ['common'], ['chat', 'chat']):
            self.reg['sources'][0]['applies_to'] = applies
            with self.assertRaisesRegex(ValueError, 'applies_to'):
                self.run_batch('invalid')
        self.assertFalse((self.root / 'invalid').exists())

    def test_html_rejected_when_markdown_expected(self):
        _, manifest, _ = self.run_batch('html-error', body='<html>' + self.body + '</html>')
        self.assertEqual(manifest['counts']['failed'], 1)
        self.assertIn('Expected Markdown', manifest['documents'][0]['error'])

    def test_html_tables_code_and_details_preserved(self):
        raw = b'<main><h1>Reference</h1><table><tr><th>Field</th></tr><tr><td>messages</td></tr></table><details><summary>Options</summary><p>nested_parameter</p></details><pre><code>max_tokens = 100</code></pre><script>unwanted_script</script></main>'
        text, method, _, _ = collect.extract(raw, 'https://example.org/doc',
                                             {'format': 'html', 'selector': 'main'})
        for marker in ('messages', 'nested_parameter', 'max_tokens = 100'):
            self.assertIn(marker, text.replace('\\_', '_'))
        self.assertNotIn('unwanted_script', text)
        self.assertEqual(method, 'html:main')

    def test_standalone_cli_resolves_output_from_working_directory(self):
        # Run with only the skill's scripts and a supplied registry; no repository runner.
        self.reg['sources'][0]['url'] = 'http://example.org/not-allowed'
        (self.root / 'sources.json').write_text(json.dumps(self.reg))
        result = subprocess.run([sys.executable, str(SKILL / 'scripts/collect.py'),
            '--registry', 'sources.json', '--output', 'results/run-001'],
            cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertTrue((self.root / 'results/run-001/report.md').is_file())
        summary = json.loads(result.stdout)
        self.assertEqual(summary['failed'], 1)
        self.assertEqual(Path(summary['output']), self.root / 'results/run-001')

    def test_default_cli_directory_uses_utc_plus_eight_and_refuses_collision(self):
        registry = self.root / 'empty.json'
        registry.write_text(json.dumps({'vendors': {}, 'sources': [], 'gaps': []}))
        # The second case crosses a year boundary in UTC+08:00.
        for instant, expected in (
            (dt.datetime(2026, 12, 4, 1, 35, 59, tzinfo=dt.timezone.utc), '202612040935'),
            (dt.datetime(2026, 12, 31, 16, 5, tzinfo=dt.timezone.utc), '202701010005'),
        ):
            class FrozenDateTime(dt.datetime):
                @classmethod
                def now(cls, tz=None):
                    return instant.astimezone(tz)
            with self.subTest(expected=expected), contextlib.chdir(self.root), \
                    patch.object(collect.dt, 'datetime', FrozenDateTime), \
                    patch.object(sys, 'argv', ['collect.py', '--registry', str(registry)]), \
                    contextlib.redirect_stdout(io.StringIO()) as stdout:
                self.assertEqual(collect.main(), 0)
                self.assertEqual(Path(json.loads(stdout.getvalue())['output']), self.root / expected)
                manifest = self.root / expected / 'manifest.json'
                previous = manifest.read_bytes()
                with self.assertRaisesRegex(FileExistsError, 'Choose another --output'):
                    collect.main()
                self.assertEqual(manifest.read_bytes(), previous)


if __name__ == '__main__':
    unittest.main()
