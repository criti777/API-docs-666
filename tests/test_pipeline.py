import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import run_daily
from validate_baseline import validate


class PipelineTests(unittest.TestCase):
    def test_shared_source_migration_changes_and_failure_fan_out(self):
        template = self.reg['sources'][0]
        self.reg['sources'] = [dict(template, source_id='example-' + p, protocol=p,
            url='https://example.org/' + p + '.md') for p in ('chat', 'anthropic', 'responses')]
        shared = dict(template, source_id='example-thinking', page_id='thinking',
            url='https://example.org/thinking.md')
        self.reg['sources'].append(shared)
        self.reg['excluded_sources'] = [dict(template, source_id='excluded',
            url='https://example.org/excluded.md', exclusion_reason='outside scope')]
        self.save_registry()
        body = '# API\n\nmessages: array\nmax_tokens: 100\n'
        common_body = [body]
        def fetch(url, timeout):
            text = common_body[0] if url.endswith('thinking.md') else body
            if isinstance(text, Exception):
                raise text
            return text.encode(), url, 200, {'Content-Type':'text/markdown'}
        def batch(name):
            with patch.object(run_daily.collect, 'read_url', side_effect=fetch) as reader:
                result = run_daily.run(self.registry, self.state, None, name)
            self.assertEqual(reader.call_count, 4)  # one fetch for the shared source, no excluded fetch
            return self.state / 'runs' / name, result
        batch('old-layout')
        shared.update(protocol='common', applies_to=['chat', 'anthropic', 'responses'])
        self.save_registry()
        root, _ = batch('new-layout')
        manifest = json.loads((root / 'manifest.json').read_text())
        doc = next(d for d in manifest['documents'] if d['source_id']=='example-thinking')
        self.assertEqual(doc['change_status'], 'unchanged')
        self.assertEqual(doc['body_path'], 'example/common/thinking.md')
        self.assertEqual(manifest['removed_source_ids'], [])
        self.assertFalse((root / 'example/chat/thinking.md').exists())
        for protocol in ('chat', 'anthropic', 'responses'):
            index = json.loads((root / 'example' / protocol / 'index.json').read_text())
            self.assertEqual(index['shared_sources'], ['example-thinking'])
            self.assertIn('example-thinking', index['sources'])
        common_body[0] = body.replace('100', '200')
        root, _ = batch('changed')
        changes = json.loads((root / 'changes.json').read_text())
        changed = next(d for d in changes['documents'] if d['source_id']=='example-thinking')
        self.assertEqual(changed['change_status'], 'content_changed')
        self.assertEqual(changed['affected_protocols'], ['chat', 'anthropic', 'responses'])
        self.assertTrue((root / changed['diff_path']).is_file())
        common_body[0] = TimeoutError('shared doc unavailable')
        root, summary = batch('failed')
        self.assertEqual(summary['failed'], 1)
        for protocol in ('chat', 'anthropic', 'responses'):
            index = json.loads((root / 'example' / protocol / 'index.json').read_text())
            self.assertEqual(index['coverage_status'], 'incomplete')
        path = root / 'example/chat/index.json'
        index = json.loads(path.read_text()); index['sources'].remove('example-thinking')
        path.write_text(json.dumps(index))
        with self.assertRaisesRegex(ValueError, 'Slot source mismatch'):
            validate(root / 'manifest.json')

    def test_common_source_requires_valid_protocol_scope(self):
        self.reg['sources'][0]['protocol'] = 'common'
        for applies in (None, [], ['common'], ['chat', 'chat']):
            self.reg['sources'][0]['applies_to'] = applies
            self.save_registry()
            with self.assertRaisesRegex(ValueError, 'applies_to'):
                self.run_batch('invalid-common')
        self.assertFalse((self.state / 'runs/invalid-common').exists())

    def test_native_markdown_uses_case_insensitive_content_type(self):
        self.reg['sources'][0]['expected_content_type'] = 'text/markdown'
        self.save_registry()
        with patch.object(run_daily.collect, 'read_url', return_value=(b'# API\nmessages: array, model: string\n', 'https://example.org/chat.md', 200, {'content-type':'text/markdown; charset=utf-8'})):
            summary = run_daily.run(self.registry, self.state, None, 'native')
        self.assertEqual(summary['fetched'], 1)
        manifest = json.loads((self.state / summary['manifest_path']).read_text())
        self.assertIn('text/markdown', manifest['documents'][0]['attempts'][0]['content_type'])
        with patch.object(run_daily.collect, 'read_url', return_value=(b'<html>messages are not an API doc</html>', 'https://example.org/chat.md', 200, {'content-type':'text/html'})):
            summary = run_daily.run(self.registry, self.state, None, 'fake-md')
        self.assertEqual(summary['failed'], 1)

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.state = self.root / 'state'
        self.registry = self.root / 'sources.json'
        self.reg = {
            'schema_version': '1.0', 'vendors': {'example': 'Example'},
            'protocols': ['chat', 'anthropic', 'responses'], 'gaps': [], 'exclusions': [],
            'sources': [{'source_id': 'example-chat', 'vendor': 'example', 'protocol': 'chat',
                'page_id': 'reference', 'url': 'https://example.org/chat.md', 'variant': 'openai',
                'role': 'reference', 'relationship': 'primary', 'locale': 'en', 'scope': 'test',
                'official_evidence': 'fixture', 'review_status': 'content_review_required',
                'min_chars': 20, 'required_markers': ['messages']}]}
        self.save_registry()

    def save_registry(self):
        self.registry.write_text(json.dumps(self.reg), encoding='utf-8')

    def run_batch(self, name, body='# API\n\nmessages: array\nmax_tokens: 100\n', error=None):
        response = (body.encode(), 'https://example.org/chat.md', 200, {'Content-Type': 'text/markdown'})
        with patch.object(run_daily.collect, 'read_url', side_effect=error, return_value=response):
            summary = run_daily.run(self.registry, self.state, None, name)
        manifest = json.loads((self.state / summary['manifest_path']).read_text())
        return summary, manifest['documents'][0]

    def test_cross_day_changes_and_failure_recovery(self):
        _, first = self.run_batch('day1')
        self.assertEqual(first['change_status'], 'baseline')
        _, second = self.run_batch('day2')
        self.assertEqual(second['change_status'], 'unchanged')
        summary, failed = self.run_batch('day3', error=TimeoutError('fixture timeout'))
        self.assertEqual(summary['failed'], 1)
        self.assertEqual(failed['change_status'], 'unknown_fetch_failed')
        self.assertEqual(failed['last_success']['origin_manifest'], '../day2/manifest.json')
        _, failed_again = self.run_batch('day4', error=TimeoutError('fixture timeout'))
        self.assertEqual(failed_again['last_success']['origin_manifest'], '../day2/manifest.json')
        summary, recovered = self.run_batch('day5', '# API\n\nmessages: array\nmax_tokens: 200\n')
        self.assertEqual(recovered['change_status'], 'content_changed')
        self.assertTrue(recovered['previous_check_failed'])
        diff = (self.state / 'runs/day5/diffs/example-chat.diff').read_text()
        self.assertIn('-max_tokens: 100', diff)
        self.assertIn('+max_tokens: 200', diff)
        latest = json.loads((self.state / 'latest.json').read_text())
        self.assertEqual(latest['run_id'], 'day5')
        self.assertEqual(summary['failed'], 0)
        self.assertFalse(recovered['comparison_ready'])

    def test_duplicate_paths_and_immutable_runs(self):
        duplicate = dict(self.reg['sources'][0], source_id='different-id')
        self.reg['sources'].append(duplicate)
        self.save_registry()
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            self.run_batch('bad')
        self.assertFalse((self.state / 'runs/bad').exists())
        self.reg['sources'].pop()
        self.save_registry()
        self.run_batch('day1')
        with self.assertRaises(FileExistsError):
            self.run_batch('day1')

    def test_tampering_blocks_next_pointer_update(self):
        self.run_batch('day1')
        (self.state / 'runs/day1/example/chat/reference.md').write_text('tampered')
        with self.assertRaisesRegex(ValueError, 'Hash mismatch'):
            self.run_batch('day2')
        self.assertEqual(json.loads((self.state / 'latest.json').read_text())['run_id'], 'day1')

    def test_known_partial_is_preserved(self):
        self.reg['sources'][0]['known_extraction_gaps'] = 'Nested fields absent'
        self.save_registry()
        _, doc = self.run_batch('day1')
        self.assertEqual(doc['review_status'], 'partial')
        self.assertFalse(doc['comparison_ready'])

    def test_normalizer_and_url_changes_are_not_content_changes(self):
        self.run_batch('day1')
        with patch.object(run_daily.collect, 'VERSION', '999'):
            _, doc = self.run_batch('day2')
        self.assertEqual(doc['change_status'], 'unknown_normalizer_changed')
        self.run_batch('day3')
        with patch.object(run_daily.collect, 'read_url', return_value=(b'messages: [] some fixture text', 'https://example.org/new.md', 200, {'Content-Type': 'text/markdown'})):
            summary = run_daily.run(self.registry, self.state, None, 'day4')
        doc = json.loads((self.state / summary['manifest_path']).read_text())['documents'][0]
        self.assertEqual(doc['change_status'], 'source_changed_review_required')

    def test_broken_state_pointer_and_concurrent_run_rejected(self):
        self.state.mkdir()
        (self.state / 'latest.json').write_text(json.dumps({'manifest_path': 'missing.json'}))
        with self.assertRaises(FileNotFoundError):
            self.run_batch('day1')
        (self.state / '.collector.lock').write_text('other process')
        with self.assertRaises(FileExistsError):
            self.run_batch('day1')
        self.assertEqual((self.state / '.collector.lock').read_text(), 'other process')

    def test_seed_is_self_contained(self):
        self.run_batch('seed')
        old_state = self.state
        self.state = self.root / 'fresh'
        response = (b'messages: [] some fixture text', 'https://example.org/chat.md', 200, {'Content-Type': 'text/markdown'})
        with patch.object(run_daily.collect, 'read_url', return_value=response):
            summary = run_daily.run(self.registry, self.state, old_state / 'runs/seed', 'day2')
        manifest = json.loads((self.state / summary['manifest_path']).read_text())
        self.assertEqual(manifest['previous_manifest'], '../seed/manifest.json')
        validate(self.state / 'runs/seed/manifest.json')


if __name__ == '__main__':
    unittest.main()
