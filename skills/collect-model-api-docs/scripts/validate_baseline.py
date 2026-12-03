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
    if manifest.get('schema_version') not in ('1.0', '2.0'):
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
        protocols = ('chat', 'anthropic', 'responses')
        if doc['protocol'] not in (*protocols, 'common'):
            errors.append('Invalid protocol ' + sid)
        if doc['protocol'] == 'common':
            applies = doc.get('applies_to')
            if manifest['schema_version'] != '2.0' or not isinstance(applies, list) or not applies or any(p not in protocols for p in applies) or len(applies) != len(set(applies)):
                errors.append('Invalid common source applies_to ' + sid)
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
            slot_path = root / vendor / protocol / 'index.json'
            if not slot_path.is_file():
                errors.append('Missing vendor/protocol slot ' + vendor + '/' + protocol)
            elif manifest['schema_version'] == '2.0':
                slot = json.loads(slot_path.read_text(encoding='utf-8'))
                direct = [d['source_id'] for d in manifest['documents'] if d['vendor'] == vendor and d['protocol'] == protocol]
                shared = [d['source_id'] for d in manifest['documents'] if d['vendor'] == vendor and d['protocol'] == 'common' and protocol in d.get('applies_to', [])]
                for key, expected in [('sources', direct + shared), ('direct_sources', direct), ('shared_sources', shared)]:
                    actual = slot.get(key, [])
                    if sorted(actual) != sorted(expected):
                        errors.append('Slot source mismatch ' + vendor + '/' + protocol + ' ' + key)
                if shared and (not direct or any(d['fetch_status'] != 'fetched' for d in manifest['documents'] if d['source_id'] in shared)) and slot.get('coverage_status') != 'incomplete':
                    errors.append('Shared-only or failed dependency marked complete ' + vendor + '/' + protocol)
        common = [d for d in manifest['documents'] if d['vendor'] == vendor and d['protocol'] == 'common']
        if common:
            path = root / vendor / 'common' / 'index.json'
            if not path.is_file():
                errors.append('Missing common index ' + vendor)
            else:
                index = json.loads(path.read_text(encoding='utf-8'))
                if sorted(index.get('sources', [])) != sorted(d['source_id'] for d in common) or index.get('applies_to') != {d['source_id']:d.get('applies_to') for d in common}:
                    errors.append('Common index mismatch ' + vendor)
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
