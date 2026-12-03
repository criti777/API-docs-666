from pathlib import Path
import sys
import unittest
import test_pipeline
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from public_content import redact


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
    save_registry = test_pipeline.PipelineTests.save_registry
    run_batch = test_pipeline.PipelineTests.run_batch

    def test_public_capture_never_stores_raw(self):
        _, doc = self.run_batch('public', '# API\nmessages: []\nContact demo@company.test\n')
        self.assertTrue(doc['public_capture'])
        self.assertIsNone(doc['raw_path'])
        self.assertTrue(doc['raw_sha256'])
        self.assertFalse(list(self.state.glob('runs/public/*/*/raw/*')))
        text = (self.state / 'runs/public' / doc['body_path']).read_text()
        self.assertNotIn('demo@company.test', text)
        _, next_doc = self.run_batch('next', '# API\nmessages: []\nContact demo@company.test\n')
        self.assertEqual(next_doc['change_status'], 'unchanged')
