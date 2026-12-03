#!/usr/bin/env python3
"""Portable, unattended entry point for skill 1; no LLM keys required."""
from __future__ import annotations
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import difflib
import json
import os
from pathlib import Path
import re
import shutil
import sys

REPO = Path(__file__).resolve().parents[1]
SKILL = REPO / 'skills' / 'collect-model-api-docs'
sys.path.insert(0, str(SKILL / 'scripts'))
import collect
from validate_baseline import validate


def relative(path: Path, start: Path) -> str:
    return Path(os.path.relpath(path, start)).as_posix()


def source_baseline(old: dict, old_manifest: Path, new_root: Path) -> dict:
    result = json.loads(json.dumps(old))
    for doc in result['documents']:
        if doc.get('last_success'):
            ref = doc['last_success'].get('origin_manifest', 'manifest.json')
            doc['last_success']['origin_manifest'] = relative(old_manifest.parent / ref, new_root)
    return {d['source_id']: d for d in result['documents']}


def resolve_previous_body(doc: dict, previous_manifest: Path) -> Path | None:
    if doc.get('fetch_status') == 'fetched' and doc.get('body_path'):
        return previous_manifest.parent / doc['body_path']
    success = doc.get('last_success') or {}
    if success.get('body_path'):
        origin = previous_manifest.parent / success.get('origin_manifest', 'manifest.json')
        return origin.parent / success['body_path']
    return None


def emit_changes(root: Path, manifest: dict, previous_manifest: Path | None) -> dict:
    old_docs = {}
    if previous_manifest:
        old_docs = {d['source_id']: d for d in json.loads(previous_manifest.read_text(encoding='utf-8'))['documents']}
    records = []
    for doc in manifest['documents']:
        entry = {k: doc.get(k) for k in ('source_id', 'vendor', 'protocol', 'variant', 'url', 'fetch_status', 'freshness', 'review_status', 'change_status', 'previous_check_failed')}
        entry['checked_at'] = doc['checked_at']
        entry['affected_protocols'] = collect.affected_protocols(doc)
        old = old_docs.get(doc['source_id'])
        if doc['change_status'] == 'content_changed' and old:
            old_path = resolve_previous_body(old, previous_manifest)
            if old_path and old_path.is_file():
                old_text = old_path.read_text(encoding='utf-8')
                new_text = (root / doc['body_path']).read_text(encoding='utf-8')
                diff = ''.join(difflib.unified_diff(old_text.splitlines(True), new_text.splitlines(True), fromfile='previous/' + doc['source_id'], tofile='current/' + doc['source_id'], n=3))
                path = Path('diffs') / (doc['source_id'] + '.diff')
                (root / path).parent.mkdir(exist_ok=True)
                (root / path).write_text(diff, encoding='utf-8')
                entry['diff_path'] = path.as_posix()
            else:
                entry['diff_unavailable'] = 'Previous successful body is unavailable; hash change alone is not a semantic finding.'
        records.append(entry)
    counts = Counter(d['change_status'] for d in manifest['documents'])
    result = {'schema_version': collect.SCHEMA_VERSION, 'run_id': manifest['run_id'], 'kind': 'document_text_changes_only', 'counts': dict(counts), 'documents': records, 'registry_removed_sources': manifest['removed_source_ids']}
    collect.dump(root / 'changes.json', result)
    lines = ['# 本轮文档采集结果', '', f"批次：{manifest['run_id']}", '', '这里只检测网页正文变化，不输出协议支持或跨厂商字段结论。', '', f"成功取得正文：{sum(d['fetch_status'] == 'fetched' for d in manifest['documents'])}/{len(manifest['documents'])}；字段完整性仍按每页审核状态处理。", '', '| 页面 | 状态 | 说明 |', '|---|---|---|']
    for d in records:
        extra = '[正文差异](' + d['diff_path'] + ')' if d.get('diff_path') else ''
        if d.get('previous_check_failed'):
            extra += ' 相对最近成功快照，非昨天'
        lines.append(f"| [{d['source_id']}]({d['url']}) | {d['change_status']} | {extra} |")
    lines += ['', '抓取失败不能解释为文档被删除；未找到来源不能解释为不支持；baseline表示没有可比较的旧正文。详见source-review.md及manifest.json中的gaps。']
    (root / 'changes.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return result


def run(registry_path: Path, state: Path, seed: Path | None, run_id: str, workers: int = 4, timeout: int = 30, include_raw: bool = False) -> dict:
    if not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._-]*', run_id):
        raise ValueError('run_id must be a safe directory name')
    state = state.resolve()
    state.mkdir(parents=True, exist_ok=True)
    lock = state / '.collector.lock'
    with lock.open('x', encoding='utf-8') as handle:
        handle.write(str(os.getpid()))
    try:
        reg = json.loads(registry_path.read_text(encoding='utf-8'))
        ids = [d['source_id'] for d in reg['sources']]
        paths = [(d['vendor'], d['protocol'], d['page_id']) for d in reg['sources']]
        if len(ids) != len(set(ids)) or len(paths) != len(set(paths)):
            raise ValueError('Duplicate source_id or output path')
        if not ids:
            raise ValueError('Registry has no sources')
        for d in reg['sources']:
            collect.validate_source(d)
            if d['vendor'] not in reg['vendors']:
                raise ValueError('Invalid vendor/protocol')
        root = state / 'runs' / run_id
        if root.exists():
            raise FileExistsError('Batch already exists; choose a new run ID')
        pointer = state / 'latest.json'
        previous_manifest = None
        if pointer.exists():
            previous_manifest = (state / json.loads(pointer.read_text(encoding='utf-8'))['manifest_path']).resolve()
            if not previous_manifest.is_relative_to(state):
                raise ValueError('Latest pointer escapes state directory')
            if not previous_manifest.is_file():
                raise FileNotFoundError('Previous baseline missing; refusing silent reset')
        elif seed:
            seed = seed.resolve()
            validate(seed / 'manifest.json')
            dest = state / 'runs' / seed.name
            if dest == root:
                raise ValueError('run ID collides with seed baseline')
            if not dest.exists():
                shutil.copytree(seed, dest)
            validate(dest / 'manifest.json')
            previous_manifest = dest / 'manifest.json'
        previous = {}
        if previous_manifest:
            validate(previous_manifest)
            previous = source_baseline(json.loads(previous_manifest.read_text(encoding='utf-8')), previous_manifest, root)
        root.mkdir(parents=True)
        started = collect.now()
        with ThreadPoolExecutor(max_workers=max(1, min(workers, 8))) as pool:
            docs = list(pool.map(lambda d: collect.capture(dict(d, public_capture=not include_raw), root, previous, timeout), reg['sources']))
        for d in docs:
            # A successful HTTP fetch cannot clear a known extraction limitation.
            if d.get('known_extraction_gaps') and d['fetch_status'] == 'fetched':
                d.update(review_status='partial', comparison_ready=False, review_note=d['known_extraction_gaps'])
            collect.dump(root / d['vendor'] / d['protocol'] / (d['page_id'] + '.meta.json'), d)
        manifest = {'schema_version': collect.SCHEMA_VERSION, 'run_id': run_id, 'started_at': started, 'completed_at': collect.now(), 'normalizer_version': collect.VERSION + ('-public' if not include_raw else ''), 'previous_manifest': relative(previous_manifest, root) if previous_manifest else None, 'registry': reg, 'documents': docs, 'removed_source_ids': sorted(set(previous) - set(ids))}
        collect.dump(root / 'manifest.json', manifest)
        collect.render(root, manifest)
        validate(root / 'manifest.json')
        changes = emit_changes(root, manifest, previous_manifest)
        summary = {'run_id': run_id, 'manifest_path': relative(root / 'manifest.json', state), 'report_path': relative(root / 'changes.md', state), 'completed_at': manifest['completed_at'], 'fetched': sum(d['fetch_status'] == 'fetched' for d in docs), 'total': len(docs), 'failed': sum(d['fetch_status'] != 'fetched' for d in docs), 'counts': changes['counts']}
        # Publish pointer only after all files and their integrity checks succeed.
        collect.dump(state / 'latest.tmp', summary)
        (state / 'latest.tmp').replace(pointer)
        (state / 'README.md').write_text('# 文档采集历史\n\n最近批次：[' + run_id + '](' + summary['report_path'] + ')。\n\n机器入口：[latest.json](latest.json)。每个runs子目录是独立快照；不要覆盖旧批次。失败也会保留记录，旧正文不会冒充今天的抓取结果。\n', encoding='utf-8')
        return summary
    finally:
        lock.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--registry', type=Path, default=SKILL / 'references' / 'sources.json')
    parser.add_argument('--state-dir', type=Path, default=REPO / 'state')
    parser.add_argument('--seed', type=Path, default=REPO / 'baselines' / '2026-12-03-initial')
    parser.add_argument('--no-seed', action='store_true')
    parser.add_argument('--include-raw', action='store_true', help='Private local use only; retain original page internals')
    parser.add_argument('--run-id', default=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
    parser.add_argument('--workers', type=int, default=4)
    parser.add_argument('--timeout', type=int, default=30)
    args = parser.parse_args()
    summary = run(args.registry, args.state_dir, None if args.no_seed else args.seed, args.run_id, args.workers, args.timeout, args.include_raw)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 2 if summary['failed'] else 0

if __name__ == '__main__':
    sys.exit(main())
