import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import run_daily


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.state = self.root / 'state'
        self.registry = self.root / 'sources.json'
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
        self.registry.write_text(json.dumps(self.reg), encoding='utf-8')
        response = ((self.body if body is None else body).encode(),
                    'https://example.org/chat.md', 200, {'Content-Type': 'text/markdown'})
        with patch.object(run_daily.collect, 'read_url', side_effect=error, return_value=response) as reader:
            summary = run_daily.run(self.registry, self.state, name)
        root = self.state / 'runs' / name
        return root, summary, json.loads((root / 'manifest.json').read_text()), reader.call_count

    def test_v3_output_and_failure_do_not_reuse_previous_body(self):
        root, summary, manifest, _ = self.run_batch('day1')
        self.assertEqual(manifest['schema_version'], '3.0')
        self.assertEqual(summary['fetched'], 1)
        doc = manifest['documents'][0]
        self.assertEqual(doc['status'], 'success')
        body = (root / doc['path']).read_bytes()
        self.assertEqual(doc['sha256'], hashlib.sha256(body).hexdigest())
        self.assertEqual({str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()},
                         {'manifest.json', 'report.md', 'example/chat/reference.md'})
        self.assertTrue((root / 'example/anthropic').is_dir())
        self.assertTrue((root / 'example/responses').is_dir())
        failed_root, summary, manifest, _ = self.run_batch('day2', error=TimeoutError('fixture timeout'))
        self.assertEqual(summary['failed'], 1)
        self.assertIn('fixture timeout', manifest['documents'][0]['error'])
        self.assertFalse((failed_root / 'example/chat/reference.md').exists())
        self.assertEqual((root / doc['path']).read_bytes(), body)
        self.assertEqual(json.loads((self.state / 'latest.json').read_text())['run_id'], 'day2')

    def test_common_source_fetched_once_and_warning_retained(self):
        self.reg['sources'].append(dict(self.reg['sources'][0], source_id='shared',
            protocol='common', page_id='guide', applies_to=['chat', 'anthropic', 'responses'],
            warning='Nested fields require review'))
        root, summary, manifest, calls = self.run_batch('shared')
        self.assertEqual(calls, 2)
        shared = manifest['documents'][1]
        self.assertEqual(shared['applies_to'], ['chat', 'anthropic', 'responses'])
        self.assertEqual(shared['path'], 'example/common/guide.md')
        self.assertEqual(summary['warnings'], 1)
        self.assertEqual(len(list(root.rglob('guide.md'))), 1)

    def test_existing_batch_and_concurrent_run_are_rejected(self):
        self.run_batch('day1')
        with self.assertRaises(FileExistsError):
            self.run_batch('day1')
        self.assertEqual(json.loads((self.state / 'latest.json').read_text())['run_id'], 'day1')
        lock = self.state / '.collector.lock'
        lock.write_text('other run')
        with self.assertRaises(FileExistsError):
            self.run_batch('day2')
        self.assertEqual(lock.read_text(), 'other run')

    def test_invalid_registry_does_not_advance_pointer(self):
        self.run_batch('day1')
        self.reg['sources'].append(dict(self.reg['sources'][0], source_id='duplicate-path'))
        with self.assertRaisesRegex(ValueError, 'Duplicate output path'):
            self.run_batch('day2')
        self.assertFalse((self.state / 'runs/day2').exists())
        self.assertEqual(json.loads((self.state / 'latest.json').read_text())['run_id'], 'day1')

    def test_html_rejected_when_markdown_expected(self):
        _, summary, manifest, _ = self.run_batch('html-error', body='<html>' + self.body + '</html>')
        self.assertEqual(summary['failed'], 1)
        self.assertIn('Expected Markdown', manifest['documents'][0]['error'])

    def test_old_history_is_not_consumed_or_modified(self):
        old = self.state / 'runs/legacy'
        old.mkdir(parents=True)
        content = '{"schema_version":"2.0","documents":[]}'
        (old / 'manifest.json').write_text(content)
        (self.state / 'latest.json').write_text(json.dumps({'manifest_path': 'runs/legacy/manifest.json'}))
        _, summary, manifest, _ = self.run_batch('v3')
        self.assertEqual((old / 'manifest.json').read_text(), content)
        self.assertEqual(summary['fetched'], 1)
        self.assertNotIn('previous_manifest', manifest)

    def test_html_tables_code_and_details_preserved(self):
        raw = b'<main><h1>Reference</h1><table><tr><th>Field</th></tr><tr><td>messages</td></tr></table><details><summary>Options</summary><p>nested_parameter</p></details><pre><code>max_tokens = 100</code></pre><script>unwanted_script</script></main>'
        text, method, _, _ = run_daily.collect.extract(raw, 'https://example.org/doc', {'format': 'html', 'selector': 'main'})
        for marker in ('messages', 'nested_parameter', 'max_tokens = 100'):
            self.assertIn(marker, text.replace('\\_', '_'))
        self.assertNotIn('unwanted_script', text)
        self.assertEqual(method, 'html:main')

    def test_cli_returns_two_and_saves_report_for_failed_page(self):
        self.reg['sources'][0]['url'] = 'http://example.org/not-allowed'
        self.registry.write_text(json.dumps(self.reg))
        result = subprocess.run([sys.executable, str(run_daily.REPO / 'scripts/run_daily.py'),
            '--registry', str(self.registry), '--state-dir', str(self.state), '--run-id', 'cli'],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertTrue((self.state / 'runs/cli/report.md').is_file())
        self.assertEqual(json.loads(result.stdout)['failed'], 1)


if __name__ == '__main__':
    unittest.main()
