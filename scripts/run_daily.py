#!/usr/bin/env python3
"""Run the v3 collector and publish a pointer to the completed batch."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import sys

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / 'skills' / 'collect-model-api-docs'
sys.path.insert(0, str(SKILL / 'scripts'))
import collect


def run(registry_path, state, run_id, workers=4, timeout=30):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', run_id):
        raise ValueError('run_id must be a safe directory name')
    state = Path(state).resolve()
    state.mkdir(parents=True, exist_ok=True)
    lock = state / '.collector.lock'
    with lock.open('x', encoding='utf-8') as handle:
        handle.write(run_id)
    try:
        registry = json.loads(Path(registry_path).read_text(encoding='utf-8'))
        if not registry['sources']:
            raise ValueError('Registry has no sources')
        root = state / 'runs' / run_id
        manifest = collect.run(registry, root, workers, timeout)
        counts = manifest['counts']
        summary = {
            'run_id': run_id,
            'manifest_path': f'runs/{run_id}/manifest.json',
            'report_path': f'runs/{run_id}/report.md',
            'completed_at': manifest['completed_at'],
            'fetched': counts['success'], 'total': counts['total'],
            'failed': counts['failed'], 'warnings': counts['warnings'],
        }
        # Only advance the pointer after both collector output files exist.
        if not (root / 'report.md').is_file():
            raise ValueError('Collection report is missing')
        collect.dump(state / 'latest.tmp', summary)
        (state / 'latest.tmp').replace(state / 'latest.json')
        (state / 'README.md').write_text(
            '# 文档采集历史\n\n最近批次：[' + run_id + '](' + summary['report_path'] +
            ')。\n\n机器入口：[latest.json](latest.json)。每轮独立保存，失败不复用旧正文。'
            'v3批次只保存manifest、report及正文；旧批次保持原格式。\n', encoding='utf-8')
        return summary
    finally:
        lock.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--registry', type=Path, default=SKILL / 'references/sources.json')
    parser.add_argument('--state-dir', type=Path, default=REPO / 'state')
    parser.add_argument('--run-id', default=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--timeout', type=int, default=30)
    args = parser.parse_args()
    summary = run(args.registry, args.state_dir, args.run_id, args.workers, args.timeout)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 2 if summary['failed'] else 0


if __name__ == '__main__':
    sys.exit(main())
