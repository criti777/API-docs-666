#!/usr/bin/env python3
"""Offline integrity validation; not a claim of official document completeness."""
import hashlib
import json
from pathlib import Path
import sys


def validate(manifest_path: Path) -> dict:
    root = Path(manifest_path).resolve().parent
    manifest = json.loads(Path(manifest_path).read_text(encoding='utf-8'))
    errors, ids, paths = [], set(), set()
    if manifest.get('schema_version') != '1.0':
        errors.append('Unsupported schema version')

    def check_file(rel, expected_hash, label):
        path = (root / rel).resolve()
        if not path.is_relative_to(root):
            errors.append('Path escapes batch ' + label)
        elif not path.is_file():
            errors.append('Missing file ' + rel)
        elif hashlib.sha256(path.read_bytes()).hexdigest() != expected_hash:
            errors.append('Hash mismatch ' + label)

    for doc in manifest['documents']:
        sid = doc['source_id']
        if sid in ids:
            errors.append('Duplicate source_id ' + sid)
        ids.add(sid)
        if doc['protocol'] not in ('chat', 'anthropic', 'responses'):
            errors.append('Invalid protocol ' + sid)
        meta = root / doc['vendor'] / doc['protocol'] / (doc['page_id'] + '.meta.json')
        if not meta.resolve().is_relative_to(root):
            errors.append('Metadata path escapes batch ' + sid)
        elif not meta.is_file() or json.loads(meta.read_text(encoding='utf-8')) != doc:
            errors.append('Metadata mismatch ' + sid)
        for label in ('body', 'raw'):
            rel = doc.get(label + '_path')
            if rel:
                check_file(rel, doc.get(label + '_sha256'), sid + ' ' + label)
                if label == 'body':
                    if rel in paths:
                        errors.append('Body path collision ' + rel)
                    paths.add(rel)
        for attempt in doc.get('attempts', []):
            if attempt.get('raw_path'):
                check_file(attempt['raw_path'], attempt.get('raw_sha256'), sid + ' attempt')
        if doc.get('public_capture') and (doc.get('raw_path') or any(a.get('raw_path') for a in doc.get('attempts', []))):
            errors.append('Public capture contains original page internals ' + sid)
        if doc.get('fetch_status') == 'fetched' and not doc.get('body_path'):
            errors.append('Successful fetch has no body ' + sid)
        if doc.get('comparison_ready') and (doc.get('fetch_status') != 'fetched' or doc.get('review_status') != 'verified' or doc.get('freshness') == 'cached_unknown'):
            errors.append('Invalid comparison readiness ' + sid)
    for vendor in manifest['registry']['vendors']:
        for protocol in ('chat', 'anthropic', 'responses'):
            if not (root / vendor / protocol / 'index.json').is_file():
                errors.append('Missing vendor/protocol slot ' + vendor + '/' + protocol)
    result = {'valid': not errors, 'documents': len(ids), 'errors': errors}
    if errors:
        raise ValueError(json.dumps(result, ensure_ascii=False))
    return result


def main():
    try:
        result = validate(Path(sys.argv[1]))
    except (ValueError, OSError, KeyError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
