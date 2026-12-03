#!/usr/bin/env python3
"""Record a human/agent content review or import a transparently acquired fallback."""
import argparse,json,re
from urllib.parse import urljoin
from pathlib import Path
from collect import dump,render,normalize,digest,extract,now,VERSION

def main():
    ap=argparse.ArgumentParser();ap.add_argument('action',choices=['review','import']);ap.add_argument('--manifest',required=True);ap.add_argument('--source-id',required=True);ap.add_argument('--note',required=True)
    ap.add_argument('--status',choices=['verified','partial','unresolved'],default='partial');ap.add_argument('--file');ap.add_argument('--url');ap.add_argument('--method');ap.add_argument('--captured-at');ap.add_argument('--format',choices=['html','markdown'],default='markdown');ap.add_argument('--full',action='store_true');ap.add_argument('--freshness',choices=['live_browser','official_export','cached_unknown'],default='cached_unknown')
    a=ap.parse_args();path=Path(a.manifest);root=path.parent;m=json.loads(path.read_text());d=next((d for d in m['documents'] if d['source_id']==a.source_id),None)
    if not d:raise SystemExit('Unknown source_id')
    if a.action=='import':
        if a.status=='verified' and not a.full: raise SystemExit('Cannot verify explicitly partial capture')
        if not all([a.file,a.url,a.method,a.captured_at]):raise SystemExit('import requires --file, --url, --method, --captured-at')
        raw=Path(a.file).read_bytes()
        if a.format=='html':body,method,links,canonical=extract(raw,a.url,d,'text/html')
        else:
            body=normalize(raw.decode('utf-8'));method=a.method;canonical=None
            links=[{'label':x,'url':urljoin(a.url,y)} for x,y in re.findall(r'\[([^\]]+)\]\(([^\s)]+)\)',body)]
        if len(body)<d.get('min_chars',300):raise SystemExit('Imported body is too short')
        missing=[x for x in d.get('required_markers',[]) if x.lower() not in body.lower()]
        if missing:raise SystemExit('Imported body missing markers: '+','.join(missing))
        suffix='html' if a.format=='html' else 'md'
        rawrel=Path(d['vendor'])/d['protocol']/'raw'/(d['page_id']+'-import.'+suffix)
        if (root/rawrel).exists():raise SystemExit('Do not overwrite a prior imported artifact')
        (root/rawrel).parent.mkdir(parents=True,exist_ok=True);(root/rawrel).write_bytes(raw)
        bodyrel=Path(d['vendor'])/d['protocol']/(d['page_id']+'.md');(root/bodyrel).write_text(body)
        d['attempts'].append({'method':a.method,'url':a.url,'captured_at':a.captured_at,'imported_at':now(),'raw_path':str(rawrel),'raw_sha256':digest(raw),'is_full_capture':a.full})
        d.update(fetch_status='fetched',body_path=str(bodyrel),raw_path=str(rawrel),body_sha256=digest(body.encode()),raw_sha256=digest(raw),body_chars=len(body),final_url=a.url,canonical_url=canonical,extraction_method=method,body_links=links,import_method=a.method,imported_at=now(),captured_at=a.captured_at,is_full_capture=a.full,normalizer_version=VERSION)
        d.update(imported_from_url=a.url,freshness=a.freshness,http_status=None,response_headers={})
        old=d.get('previous_body_sha256')
        if not old:d['change_status']='baseline'
        elif d.get('previous_normalizer_version')!=VERSION:d['change_status']='unknown_normalizer_changed'
        elif d.get('previous_final_url')!=a.url:d['change_status']='source_changed_review_required'
        else:d['change_status']='unchanged' if old==d['body_sha256'] else 'content_changed'
        d['last_success']={k:d.get(k) for k in ['source_id','body_sha256','body_path','normalizer_version','final_url','checked_at','extraction_method']}
    if d.get('last_success') and a.action=='import':d['last_success']['origin_manifest']='manifest.json'
    if a.status=='verified' and (d['fetch_status']!='fetched' or d.get('is_full_capture') is False):raise SystemExit('Cannot verify failed or explicitly partial capture')
    d.update(review_status=a.status,review_note=a.note,reviewed_at=now(),comparison_ready=a.status=='verified' and d['role']!='candidate' and d.get('freshness')!='cached_unknown')
    dump(root/d['vendor']/d['protocol']/(d['page_id']+'.meta.json'),d)
    dump(path,m);render(root,m)
    print(json.dumps({'source_id':d['source_id'],'fetch_status':d['fetch_status'],'review_status':d['review_status'],'comparison_ready':d['comparison_ready']},ensure_ascii=False))
if __name__=='__main__':main()
