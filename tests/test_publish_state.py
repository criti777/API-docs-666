import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from publish_state import prepare, publish, git


class SnapshotBranchTests(unittest.TestCase):
    def test_first_push_and_next_run_restore_history(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            remote = root / 'remote.git'
            subprocess.run(['git', 'init', '--bare', str(remote)], check=True, capture_output=True)
            first, second = root / 'first', root / 'second'
            prepare(first, str(remote))
            (first / 'runs/day1').mkdir(parents=True)
            (first / 'runs/day1/body.md').write_text('first capture')
            (first / 'latest.json').write_text(json.dumps({'run_id': 'day1'}))
            (first / 'README.md').write_text('history')
            publish(first, 'day1')
            prepare(second, str(remote))
            self.assertEqual((second / 'runs/day1/body.md').read_text(), 'first capture')
            with self.assertRaisesRegex(ValueError, 'not finalized'):
                publish(second, 'day2')
            (second / 'runs/day2').mkdir()
            (second / 'runs/day2/body.md').write_text('second capture')
            (second / 'latest.json').write_text(json.dumps({'run_id': 'day2'}))
            publish(second, 'day2')
            self.assertEqual(git(second, 'status', '--porcelain').stdout.strip(), '')
            self.assertTrue((second / 'runs/day1/body.md').exists())


if __name__ == '__main__':
    unittest.main()
