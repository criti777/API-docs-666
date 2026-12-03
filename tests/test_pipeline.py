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
