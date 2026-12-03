#!/usr/bin/env python3
"""Capture official documentation. No inference requests or cross-vendor comparison."""
import os
import argparse, concurrent.futures, datetime as dt, hashlib, json, re, sys
import urllib.request, urllib.error
from urllib.parse import urlsplit, urlunsplit, quote, urljoin
from pathlib import Path
try:
    from bs4 import BeautifulSoup
    from markdownify import markdownify
except ImportError:
    sys.exit('Install beautifulsoup4 and markdownify in the execution environment first.')
from public_content import redact, redact_values, PUBLIC_VERSION
VERSION = '1.3.0'
PROTOCOLS = ('chat', 'anthropic', 'responses')
SCHEMA_VERSION = '2.0'

def affected_protocols(source):
    return source['applies_to'] if source['protocol'] == 'common' else [source['protocol']]

def validate_source(source):
    for key in ('vendor', 'page_id', 'source_id'):
        safe_id(source[key])
    if source['protocol'] not in (*PROTOCOLS, 'common'):
        raise ValueError('Invalid protocol')
    if source['protocol'] == 'common':
        applies = source.get('applies_to')
        if not isinstance(applies, list) or not applies or any(p not in PROTOCOLS for p in applies) or len(applies) != len(set(applies)):
            raise ValueError('common source requires unique valid applies_to protocols')
def now(): return dt.datetime.now(dt.timezone.utc).isoformat()
def digest(b): return hashlib.sha256(b).hexdigest()
def dump(p, data): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def safe_id(s):
    if not re.fullmatch(r'[a-z0-9][a-z0-9._-]*', s): raise ValueError('Unsafe identifier: '+s)
    return s

def normalize(text):
    # Preserve code indentation, table values, numbers and inline whitespace.
    text=text.replace('\r\n','\n').replace('\r','\n').replace('\u200b','').replace('\ufeff','')
    return text.strip()+'\n'

def extract(raw, url, source, content_type=''):
    text=raw.decode('utf-8-sig',errors='replace')
    if 'text/markdown' in content_type or (urlsplit(url).path.endswith(('.md','.txt')) and not text.lstrip().startswith(('<!','<html'))):
        links=[{'label':m[0],'url':urljoin(url,m[1])} for m in re.findall(r'\[([^\]]+)\]\(([^\s)]+)\)',text)]
        return normalize(text), 'official_markdown', links, None
    soup=BeautifulSoup(text,'html.parser')
    canonical=soup.find('link',rel='canonical')
    canonical=urljoin(url,canonical.get('href','')) if canonical else None
    selector=source.get('selector')
    if not selector:
        host=urlsplit(url).hostname
        selector={'support.huaweicloud.com':'.topic', 'api-docs.deepseek.com':'article', 'docs.bigmodel.cn':'#content-area'}.get(host,'article, main')
    node=soup.select_one(selector)
    if node is None: raise ValueError('BODY_SELECTOR_MISSING: '+selector)
    links=[{'label':a.get_text(' ',strip=True),'url':urljoin(url,a['href'])} for a in node.find_all('a',href=True)]
    # Remove only proven-redundant Volc search copies, not collapsed schema branches.
    if urlsplit(url).hostname=='docs.volcengine.com':
        copies=list(node.select('div[aria-hidden="true"][hidden="until-found"]'))
        hidden_text=[t.get_text('\n',strip=True) for t in copies]
        probe=BeautifulSoup(str(node),'html.parser')
        for t in probe.select('div[aria-hidden="true"][hidden="until-found"]'): t.decompose()
        canon=lambda x: re.sub(r'\s+','',x.replace('\u200b','').lstrip('* \t\n'))
        retained=''.join(canon(line) for line in probe.get_text('\n',strip=True).splitlines())
        if all(not canon(line) or canon(line) in retained for text in hidden_text for line in text.splitlines()):
            for t in copies: t.decompose()
    # These are UI chrome. Do NOT remove details/summary or hidden parameter variants.
    for t in node.select('script, style, nav, footer, noscript, svg'): t.decompose()
    # Tabs/buttons can encode HTTP status, model variants and schema branches. Keep text.
    for a in node.find_all('a',href=True): a['href']=urljoin(url,a['href'])
    # Volcengine uses styled divs for headings. Preserve their hierarchy.
    for t in node.select('[class*="heading-h"]'):
        m=re.search(r'heading-h([1-6])',' '.join(t.get('class',[])))
        if m: t.name='h'+m.group(1)
    md=markdownify(str(node),heading_style='ATX',bullets='-',strip=['img'])
    return normalize(md), 'html:'+selector, links, canonical

def read_url(u, timeout):
    p=urlsplit(u)
    if p.scheme!='https' or not p.hostname or p.username or p.password: raise ValueError('Only public HTTPS documentation URLs are allowed')
    url=urlunsplit((p.scheme,p.netloc,quote(p.path,safe='/%:@'),quote(p.query,safe='=&%:/?+'),''))
    request=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; API-Doc-Baseline/1.0)','Accept-Language':'zh-CN,zh;q=0.9,en;q=0.5'})
    with urllib.request.urlopen(request,timeout=timeout) as r:
        raw=r.read(20*1024*1024+1)
        if len(raw)>20*1024*1024: raise ValueError('RESPONSE_TOO_LARGE')
        return raw,r.url,r.status,dict(r.headers)

def capture(source, root, previous, timeout):
    base=Path(source['vendor'])/source['protocol']
    stem=source['page_id']; safe_id(stem)
    public = source.get('public_capture', False)
    version = VERSION + '-public' if public else VERSION
    result=dict(source,checked_at=now(),fetch_status='failed',comparison_ready=False,freshness='live_http',attempts=[],normalizer_version=version)
    urls=source.get('fetch_urls',[source['url']])
    for n,u in enumerate(urls):
        attempt={'url':u,'started_at':now()}
        try:
            raw, final, code, headers=read_url(u,timeout)
            rel=base/'raw'/f'{stem}-{n}.bin'
            (root/base).mkdir(parents=True,exist_ok=True)
            if not public:
                (root/rel).parent.mkdir(parents=True,exist_ok=True); (root/rel).write_bytes(raw)
            attempt.update(http_status=code,final_url=final,raw_path=None if public else str(rel),raw_sha256=digest(raw),content_type=next((v for k,v in headers.items() if k.lower()=='content-type'),''))
            expected_type=source.get('expected_content_type')
            if expected_type and attempt['content_type'].split(';')[0].strip().lower()!=expected_type:
                raise ValueError('UNEXPECTED_CONTENT_TYPE: '+attempt['content_type'])
            body, method, links,canonical=extract(raw,final,source,attempt['content_type'])
            if public:
                body=redact(body); links=redact_values(links)
            missing=[x for x in source.get('required_markers',[]) if x.lower() not in body.lower()]
            if len(body)<source.get('min_chars',300) or missing:
                raise ValueError('BODY_VALIDATION_FAILED length='+str(len(body))+' missing='+','.join(missing))
            # Fetched HTML is only a readable candidate, not a claim of exhaustive coverage.
            relbody=base/(stem+'.md');(root/relbody).write_text(body,encoding='utf-8')
            result.update(fetch_status='fetched',body_path=str(relbody),body_sha256=digest(body.encode()),body_chars=len(body),raw_path=None if public else str(rel),raw_sha256=digest(raw),final_url=final,canonical_url=canonical,http_status=code,extraction_method=method,body_links=links,response_headers={k:v for k,v in headers.items() if k.lower() in ('etag','last-modified','content-type')},review_status=source.get('review_status','content_review_required'))
            result['attempts'].append(attempt)
            break
        except Exception as e:
            attempt['error']=redact(str(e)) if public else str(e)
            if isinstance(e,urllib.error.HTTPError):
                attempt['http_status']=e.code
                error_raw=e.read(1024*1024)
                error_rel=base/'raw'/f'{stem}-{n}-http-error.bin'
                if not public:
                    (root/error_rel).parent.mkdir(parents=True,exist_ok=True);(root/error_rel).write_bytes(error_raw)
                attempt.update(raw_path=None if public else str(error_rel),raw_sha256=digest(error_raw))
            result['attempts'].append(attempt)
    old=previous.get(source['source_id'])
    result['previous_check_failed']=bool(old and old.get('fetch_status')=='failed')
    if old and old.get('fetch_status')=='failed' and old.get('last_success'): old=old['last_success']
    result['last_success']=old.get('last_success',old) if old else None
    result['previous_normalizer_version']=old.get('normalizer_version') if old else None
    result['previous_final_url']=old.get('final_url') if old else None
    result['previous_body_sha256']=old.get('body_sha256') if old else None
    if result['fetch_status']!='fetched':result['change_status']='unknown_fetch_failed'
    elif not old or not old.get('body_sha256'):result['change_status']='baseline'
    elif old.get('normalizer_version')!=version: result['change_status']='unknown_normalizer_changed'
    elif old.get('final_url')!=result.get('final_url'): result['change_status']='source_changed_review_required'
    else: result['change_status']='unchanged' if old['body_sha256']==result['body_sha256'] else 'content_changed'
    if result['fetch_status']=='fetched':
        result['last_success']={k:result.get(k) for k in ['source_id','body_sha256','body_path','normalizer_version','final_url','checked_at','extraction_method']}
        result['last_success']['origin_manifest']='manifest.json'
    if public:
        result=redact_values(result)
        result.update(raw_retention='omitted_from_public_snapshot',public_redaction_version=PUBLIC_VERSION,response_headers={})
    dump(root/base/(stem+'.meta.json'),result)
    return result

def render(root, manifest):
    reg=manifest['registry']; docs=manifest['documents']
    lines=['# 官方 API 文档采集基线','',f"采集批次：{manifest['run_id']}；完成时间：{manifest['completed_at']}",'', '本报告只说明官方来源及采集状态，不判断厂商协议兼容性。fetched 表示正文通过基础检测，不等于完整性已经人工核验。','', '| 厂商 | Chat | Anthropic | Responses |','|---|---|---|---|']
    for vendor,label in reg['vendors'].items():
        cells=[]
        for p in PROTOCOLS:
            subset=[d for d in docs if d['vendor']==vendor and p in affected_protocols(d)]
            gaps=[g['reason'] for g in reg['gaps'] if g['vendor']==vendor and g['protocol']==p]
            cell=f"{sum(d['fetch_status']=='fetched' for d in subset)}/{len(subset)} 页已抓取" if subset else '未定位明确文档'
            if gaps:cell+='；存在待核验项'
            cells.append(cell)
            directory=root/vendor/p; directory.mkdir(parents=True,exist_ok=True)
            slot={'vendor':vendor,'protocol':p,'sources':[d['source_id'] for d in subset], 'direct_sources':[d['source_id'] for d in subset if d['protocol']==p], 'shared_sources':[d['source_id'] for d in subset if d['protocol']=='common'], 'gaps':gaps,'coverage_status':'incomplete' if gaps or any(d['fetch_status']!='fetched' for d in subset) or not any(d['protocol']==p for d in subset) else 'core_pages_captured_review_pending'}
            if any(d['protocol']==p for d in subset) and not gaps and all(d.get('comparison_ready') for d in subset):slot['coverage_status']='reviewed_core_scope'
            dump(directory/'index.json',slot)
        lines.append('| '+label+' | '+' | '.join(cells)+' |')
        common=[d for d in docs if d['vendor']==vendor and d['protocol']=='common']
        if common:
            dump(root/vendor/'common'/'index.json',{'vendor':vendor,'protocol':'common','sources':[d['source_id'] for d in common],'applies_to':{d['source_id']:affected_protocols(d) for d in common}})
        readme=['# '+label+' 文档基线','','三个协议目录分别保存接口参考及协议专属说明。common为跨协议公共来源，只保存一份；各协议index.json的sources包含应读取的公共来源ID。通过manifest.json解析ID及正文路径，不要只扫描协议目录。','','| 目录 | 文件 | 用途 | 适用协议 | 官方来源 |','|---|---|---|---|---|']
        for d in docs:
            if d['vendor']!=vendor: continue
            body=f"[{d['page_id']}.md]({d['protocol']}/{d['page_id']}.md)" if d.get('body_path') else d['page_id']+'（抓取失败）'
            readme.append(f"| {d['protocol']} | {body} | {d['role']} | {', '.join(affected_protocols(d))} | [网页]({d['url']}) |")
        excluded=[s for s in reg.get('excluded_sources',[]) if s['vendor']==vendor]
        if excluded:
            readme+=['','## 暂不采集的来源','','| 来源 | 原因 |','|---|---|']
            for s in excluded:readme.append(f"| [{s['page_id']}]({s['url']}) | {s['exclusion_reason']} |")
        readme+=['','正文通过下载检查不等于字段完整性已经核验。公共文档中各章节适用范围以原文为准，不能把某协议的行为推广到全部协议。']
        (root/vendor/'README.md').write_text('\n'.join(readme)+'\n',encoding='utf-8')
    for vendor,label in reg['vendors'].items():
        lines+=['',f'## {label}','', '| 协议 | 页面 | 角色 / 变体 | 状态 | 官方 URL |','|---|---|---|---|---|']
        for d in docs:
            if d['vendor']==vendor:
                lines.append(f"| {d['protocol']} | {d['page_id']} | {d['role']} / {d['variant']} | {d['fetch_status']} | [官方页面]({d['url']}) |")
    lines+=['','## 待确认与范围说明','']
    for g in reg['gaps']:lines.append(f"- {reg['vendors'][g['vendor']]} / {g['protocol']}：{g['reason']}")
    for e in reg['exclusions']:lines.append(f"- 排除：{e['vendor']} / {e['variant']}：{e['reason']}")
    lines+=['','## 交给第二个 skill 的文件','', '`manifest.json` 是入口。读取其中的 source_id、variant、role、scope、locale、body_path、哈希、抓取状态、review_status 和 gaps，再读取对应正文。未抓取成功、候选来源和未完成完整性复核的项目必须显式处理，不能推断为不支持。']
    (root/'source-review.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--registry',required=True);ap.add_argument('--output',required=True);ap.add_argument('--previous');ap.add_argument('--workers',type=int,default=4);ap.add_argument('--timeout',type=int,default=25)
    args=ap.parse_args();reg=json.loads(Path(args.registry).read_text());root=Path(args.output).resolve()
    if root.exists(): raise SystemExit('Output must be a new run directory; never overwrite a baseline.')
    ids=[s['source_id'] for s in reg['sources']]
    if len(ids)!=len(set(ids)):raise SystemExit('Duplicate source_id')
    paths=[(s['vendor'],s['protocol'],s['page_id']) for s in reg['sources']]
    if len(paths)!=len(set(paths)):raise SystemExit('Duplicate output path')
    for s in reg['sources']:
        validate_source(s)
    previous={}
    if args.previous:
        old=json.loads(Path(args.previous).read_text());previous={d['source_id']:d for d in old['documents']}
        for doc in previous.values():
            if doc.get('last_success'):
                origin=doc['last_success'].get('origin_manifest','manifest.json')
                doc['last_success']['origin_manifest']=os.path.relpath(Path(args.previous).resolve().parent/origin,root)
    root.mkdir(parents=True);start=now()
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,min(args.workers,8))) as pool:
        docs=list(pool.map(lambda s:capture(s,root,previous,args.timeout),reg['sources']))
    manifest={'schema_version':SCHEMA_VERSION,'run_id':root.name,'started_at':start,'completed_at':now(),'normalizer_version':VERSION,'previous_manifest':os.path.relpath(Path(args.previous).resolve(),root) if args.previous else None,'registry':reg,'documents':docs,'removed_source_ids':sorted(set(previous)-set(ids))}
    dump(root/'manifest.json',manifest);render(root,manifest)
    print(json.dumps({'output':str(root),'fetched':sum(d['fetch_status']=='fetched' for d in docs),'total':len(docs),'failures':[{'source_id':d['source_id'],'attempts':d['attempts']} for d in docs if d['fetch_status']!='fetched']},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
