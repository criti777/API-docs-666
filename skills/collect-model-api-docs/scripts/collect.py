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
VERSION = '3.1.1'
PROTOCOLS = ('chat', 'anthropic', 'responses')
SCHEMA_VERSION = '3.0'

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
    if source.get('extractor') == 'siliconflow_page':
        from siliconflow_page import extract_page
        body, links = extract_page(raw, url)
        return normalize(body), 'html:siliconflow_page_v1', links, None
    text=raw.decode('utf-8-sig',errors='replace')
    if source.get('format') == 'markdown':
        if re.search(r'<(?:!doctype|html|head|body|script)\b', text[:4000], re.I):
            raise ValueError('Expected Markdown but received HTML/script')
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

def capture(source, root, timeout):
    target = f"{source['vendor']}/{source['protocol']}/{source['page_id']}.md"
    result = {k: source[k] for k in ('source_id', 'vendor', 'protocol', 'url')}
    result.update(path=target, status='failed', checked_at=now(), error=None,
                  warning=source.get('warning'), applies_to=affected_protocols(source), public_capture=True)
    try:
        raw, final, code, headers = read_url(source['url'], timeout)
        content_type = next((v for k,v in headers.items() if k.lower()=='content-type'), '')
        body, method, _, _ = extract(raw, final, source, content_type)
        body = redact(body)
        missing = [x for x in source.get('required_markers',[]) if x.lower() not in body.lower()]
        if len(body) < 300 or missing:
            raise ValueError(f'Invalid/empty body: {len(body)} characters; missing {missing}')
        (root/target).write_text(body, encoding='utf-8')
        result.update(status='success', final_url=final, method=method, sha256=digest(body.encode()))
    except Exception as error:
        result['error'] = redact(str(error))
    return result


def report(root, manifest):
    docs = manifest['documents']
    count = manifest['counts']
    lines = ['# API 文档采集报告', '',
             f"完成时间：{manifest['completed_at']}", '',
             f"登记 {count['total']} 份；成功 {count['success']} 份；失败 {count['failed']} 份；成功但有已知缺口 {count['warnings']} 份。", '',
             '成功仅表示下载与基础正文检查通过，不代表逐字段完整性已审核。失败不会用旧正文冒充本次结果。', '',
             '| 来源 ID | 下载 URL | 结果 | 正文 | 问题 |', '|---|---|---|---|---|']
    for d in docs:
        problem=(d['error'] or d.get('warning') or '').replace('|','\\|').replace('\n',' ')
        body=f"[MD]({d['path']})" if d['status']=='success' else '未生成'
        lines.append(f"| {d['source_id']} | [来源]({d['url']}) | {d['status']} | {body} | {problem} |")
    lines += ['', '## 没有文档入口的协议', '']
    for g in manifest['gaps']:
        lines.append(f"- {g['vendor']}/{g['protocol']}：{g['reason']}")
    (root/'report.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')


def run(registry, output, workers=4, timeout=30):
    root=Path(output).resolve()
    sources=registry['sources']
    for vendor in registry['vendors']:safe_id(vendor)
    for s in sources:
        validate_source(s)
        if s['vendor'] not in registry['vendors']:raise ValueError('Unknown vendor')
        if s.get('format') not in ('markdown','html'):raise ValueError('Invalid format')
        if s.get('extractor') not in (None, 'siliconflow_page'):raise ValueError('Unknown extractor')
        if s.get('extractor') == 'siliconflow_page' and (s['vendor'] != 'siliconflow' or s['format'] != 'html'):
            raise ValueError('SiliconFlow extractor requires a SiliconFlow HTML source')
    if len({s['source_id'] for s in sources})!=len(sources):raise ValueError('Duplicate source ID')
    if len({(s['vendor'],s['protocol'],s['page_id']) for s in sources})!=len(sources):raise ValueError('Duplicate output path')
    # Refuse accidental mixing with a previous run. Caller can choose a fresh path.
    try:
        root.mkdir(parents=True,exist_ok=False)
    except FileExistsError:
        raise FileExistsError(f'Output directory already exists: {root}. Choose another --output directory or retry next minute.') from None
    started=now()
    for vendor in registry['vendors']:
        for protocol in PROTOCOLS:(root/vendor/protocol).mkdir(parents=True)
    for s in sources:(root/s['vendor']/s['protocol']).mkdir(parents=True,exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,min(workers,8))) as pool:
        docs=list(pool.map(lambda s:capture(s,root,timeout),sources))
    counts={'total':len(docs),'success':sum(d['status']=='success' for d in docs),
            'failed':sum(d['status']=='failed' for d in docs),
            'warnings':sum(d['status']=='success' and bool(d.get('warning')) for d in docs)}
    manifest={'schema_version':SCHEMA_VERSION,'collector_version':VERSION,'started_at':started,
              'completed_at':now(),'counts':counts,'documents':docs,'gaps':registry.get('gaps',[])}
    dump(root/'manifest.json',manifest)
    report(root,manifest)
    return manifest


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--registry',type=Path,default=Path(__file__).resolve().parents[1]/'references/sources.json')
    ap.add_argument('--output',type=Path,
                    help='Output directory (default: ./YYYYMMDDHHmm in UTC+08:00; must not exist)')
    ap.add_argument('--workers',type=int,default=4)
    ap.add_argument('--timeout',type=int,default=30)
    args=ap.parse_args()
    if args.output is None:
        args.output=Path(dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).strftime('%Y%m%d%H%M'))
    m=run(json.loads(args.registry.read_text(encoding='utf-8')),args.output,args.workers,args.timeout)
    print(json.dumps({'output':str(args.output.resolve()),**m['counts']},ensure_ascii=False))
    return 2 if m['counts']['failed'] else 0

if __name__=='__main__':sys.exit(main())
