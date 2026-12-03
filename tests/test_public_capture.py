import unittest
from unittest.mock import patch
import test_pipeline
from public_content import redact
import run_daily


class PublicTextTests(unittest.TestCase):
    def test_redaction_preserves_field_names(self):
        text = 'messages: [] contact demo@company.test https://assets.example/file?X-Amz-Signature=secret&format=wav https://cdn.example/private/asset'
        result = redact(text)
        self.assertNotIn('demo@company.test', result)
        self.assertNotIn('secret', result)
        self.assertNotIn('/private/asset', result)
        self.assertIn('messages: []', result)
        self.assertIn('format=wav', result)


class PublicPipelineTests(unittest.TestCase):
    setUp = test_pipeline.PipelineTests.setUp
    run_batch = test_pipeline.PipelineTests.run_batch

    def test_public_capture_never_stores_raw(self):
        root, _, manifest, _ = self.run_batch('public', self.body + '\nContact demo@company.test\n')
        doc = manifest['documents'][0]
        self.assertTrue(doc['public_capture'])
        self.assertNotIn('demo@company.test', (root / doc['path']).read_text())
        self.assertFalse(list(root.rglob('raw')))
        self.assertFalse(list(root.rglob('*.meta.json')))

    def test_unexpected_collector_error_keeps_previous_pointer(self):
        self.run_batch('previous')
        pointer = (self.state / 'latest.json').read_bytes()
        with patch.object(run_daily.collect, 'run', side_effect=RuntimeError('disk failure')):
            with self.assertRaises(RuntimeError):
                self.run_batch('failed')
        self.assertEqual((self.state / 'latest.json').read_bytes(), pointer)
        self.assertFalse((self.state / '.collector.lock').exists())
