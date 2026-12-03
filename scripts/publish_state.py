#!/usr/bin/env python3
"""GitHub Actions state transport. Local collection never requires a GitHub token."""
import argparse
import base64
import json
import os
from pathlib import Path
import re
import subprocess


def git(state, *args, check=True):
    env = os.environ.copy()
    token = env.pop('GITHUB_TOKEN', '')
    if token:
        # Pass credentials only to git's environment; never persist them in state/config.
        header = 'AUTHORIZATION: basic ' + base64.b64encode(('x-access-token:' + token).encode()).decode()
        env.update(GIT_CONFIG_COUNT='1', GIT_CONFIG_KEY_0='http.https://github.com/.extraheader', GIT_CONFIG_VALUE_0=header)
    return subprocess.run(['git', '-C', str(state), *args], env=env, check=check, text=True, capture_output=True)


def prepare(state, remote):
    if state.exists() and any(state.iterdir()):
        raise ValueError('State checkout must be empty before prepare')
    state.mkdir(parents=True, exist_ok=True)
    git(state, 'init', '--initial-branch=snapshots')
    git(state, 'remote', 'add', 'origin', remote)
    probe = git(state, 'ls-remote', '--exit-code', '--heads', 'origin', 'refs/heads/snapshots', check=False)
    if probe.returncode == 0:
        git(state, 'fetch', '--depth=1', 'origin', 'snapshots')
        git(state, 'reset', '--hard', 'FETCH_HEAD')
    elif probe.returncode != 2:
        raise RuntimeError('Could not read snapshots branch: ' + probe.stderr)
    (state / '.gitattributes').write_text('* -text\n', encoding='utf-8')
    git(state, 'config', 'user.name', 'github-actions[bot]')
    git(state, 'config', 'user.email', '41898282+github-actions[bot]@users.noreply.github.com')


def publish(state, expected_run):
    latest = json.loads((state / 'latest.json').read_text(encoding='utf-8'))
    if latest['run_id'] != expected_run:
        raise ValueError('Current run was not finalized; refusing to publish stale latest pointer')
    for manifest_path in (state / 'runs').glob('*/manifest.json'):
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        if any(not d.get('public_capture') or d.get('raw_path') for d in manifest['documents']):
            raise ValueError('Refusing to publish non-public capture')
        if any(manifest_path.parent.glob('*/*/raw/*')):
            raise ValueError('Refusing to publish raw page internals')
    git(state, 'add', '--', 'runs', 'latest.json', 'README.md', '.gitattributes')
    git(state, 'commit', '-m', 'docs: capture ' + expected_run)
    # No force push: a concurrent remote writer must cause an explicit failure.
    git(state, 'push', 'origin', 'HEAD:refs/heads/snapshots')
    return latest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['prepare', 'publish'])
    parser.add_argument('--state-dir', type=Path, required=True)
    parser.add_argument('--run-id')
    args = parser.parse_args()
    repo = os.environ.get('GITHUB_REPOSITORY', '')
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo):
        raise ValueError('GITHUB_REPOSITORY must identify the target repository')
    if args.action == 'prepare':
        prepare(args.state_dir.resolve(), 'https://github.com/' + repo + '.git')
    else:
        if not args.run_id:
            parser.error('--run-id is required for publish')
        latest = publish(args.state_dir.resolve(), args.run_id)
        print(json.dumps(latest, ensure_ascii=False, indent=2))
        if os.environ.get('GITHUB_STEP_SUMMARY'):
            report = 'https://github.com/' + repo + '/blob/snapshots/' + latest['report_path']
            with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf-8') as handle:
                handle.write(f"### 本轮采集\n\n正文抓取 {latest['fetched']}/{latest['total']}；失败 {latest['failed']}。\n\n[查看采集报告与缺口]({report})\n\nHTTP成功不等于字段完整性通过。\n")


if __name__ == '__main__':
    main()
