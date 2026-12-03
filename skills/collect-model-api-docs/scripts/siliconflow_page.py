"""Extract one SiliconFlow API document from its embedded React page data.

Parse JSON/text records only; never evaluate JavaScript or follow page links.
Only the selected operation's document children and request schema are rendered.
"""
import html
import json
import re
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup
from markdownify import markdownify

ROUTES = {'chat-completions-post': '/chat/completions', 'messages-post': '/messages'}


def read_records(soup):
    chunks = []
    prefix = 'self.__next_f.push('
    for script in soup.find_all('script'):
        text = (script.string or '').strip()
        if text.startswith(prefix):
            value = json.loads(text[len(prefix):].removesuffix(';').removesuffix(')'))
            if isinstance(value, list) and len(value) > 1 and value[0] == 1:
                if not isinstance(value[1], str):
                    raise ValueError('Invalid page data chunk')
                chunks.append(value[1])
    stream = ''.join(chunks).encode('utf-8')
    if not stream:
        raise ValueError('Embedded API page data is missing')
    records, pos = {}, 0
    while pos < len(stream):
        match = re.match(rb'([0-9a-f]*):', stream[pos:])
        if not match:
            raise ValueError('Invalid page data record boundary')
        key = match[1].decode()
        pos += match.end()
        if stream[pos:pos+1] == b'T':
            comma = stream.index(b',', pos)
            size = int(stream[pos+1:comma], 16)
            pos = comma + 1
            if pos + size > len(stream):
                raise ValueError('Truncated page text record')
            records[key] = stream[pos:pos+size].decode('utf-8')
            pos += size
        else:
            end = stream.index(b'\n', pos)
            row = stream[pos:end]
            pos = end + 1
            # Module imports, preload hints, debug/error metadata are not document nodes.
            if row.startswith((b'I', b'HL', b'D', b'E', b'N')):
                continue
            records[key] = json.loads(row)
    return records


def walk(value):
    if isinstance(value, dict):
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        yield value
        for child in value:
            yield from walk(child)


def is_element(value):
    return isinstance(value, list) and len(value) == 4 and value[0] == '$' and isinstance(value[3], dict)


def fenced(text, language=''):
    fence = '`' * max(3, max((len(x) + 1 for x in re.findall(r'`+', text)), default=3))
    return fence + language + '\n' + text.rstrip('\n') + '\n' + fence


class Document:
    def __init__(self, records, url):
        self.records, self.url = records, url
        self.blocks = {}

    def resolve(self, value, stack=()):
        if value == '$undefined':
            return None
        if not isinstance(value, str):
            return value
        if value.startswith('$$'):
            return value[1:]
        match = re.fullmatch(r'\$(?:L|@)?([0-9a-f]+)((?::[^:]+)*)', value)
        if not match:
            return value
        if value in stack or len(stack) > 100:
            raise ValueError('Circular or excessive page data reference')
        result = self.records[match[1]]
        for part in match[2].split(':')[1:]:
            result = self.resolve(result, stack + (value,))
            if part == 'props' and is_element(result):
                result = result[3]
            elif isinstance(result, list):
                result = result[int(part)]
            else:
                result = result[part]
        return self.resolve(result, stack + (value,))

    def elements(self, node, depth=0):
        if depth > 150:
            raise ValueError('Document exceeds nesting limit')
        node = self.resolve(node)
        if is_element(node):
            yield node
            yield from self.elements(node[3].get('children'), depth + 1)
        elif isinstance(node, list):
            for child in node:
                yield from self.elements(child, depth + 1)

    def code_block(self, text, language=''):
        token = f'SILICONFLOWDOCBLOCK{len(self.blocks):06d}TOKEN'
        self.blocks[token] = fenced(text, language if re.fullmatch(r'[a-zA-Z0-9+-]*', language) else '')
        return '<p>' + token + '</p>'

    def render(self, node, depth=0, labels=None):
        if depth > 150:
            raise ValueError('Document exceeds nesting limit')
        node = self.resolve(node)
        if node is None or isinstance(node, bool):
            return ''
        if isinstance(node, (str, int, float)):
            return html.escape(str(node))
        if not isinstance(node, list):
            raise ValueError('Unexpected document node')
        if not is_element(node):
            return ''.join(self.render(child, depth + 1, labels) for child in node)
        tag, props = node[1], node[3]
        if tag in ('svg', 'script', 'style', 'nav', 'footer'):
            return ''
        for key in ('source', 'code'):
            if key in props:
                value = self.resolve(props[key])
                if not isinstance(value, str):
                    raise ValueError('Expected code example text')
                return self.code_block(value, props.get('lang', ''))
        raw_children = self.resolve(props.get('children'))
        # Numeric values belong to the nearest tab group, never a global label map.
        if 'defaultValue' in props and isinstance(raw_children, list) and not is_element(raw_children) and raw_children:
            tab_list = self.resolve(raw_children[0])
            if is_element(tab_list):
                triggers = self.resolve(tab_list[3].get('children'))
                if isinstance(triggers, list) and not is_element(triggers):
                    local_labels = {}
                    for trigger in triggers:
                        trigger = self.resolve(trigger)
                        if is_element(trigger):
                            value = trigger[3].get('value')
                            text = self.resolve(trigger[3].get('children'))
                            if isinstance(value, str) and isinstance(text, str):
                                local_labels[value] = text
                    if local_labels:
                        labels = local_labels
        value = props.get('value')
        if labels and value in labels and raw_children == labels[value]:
            return ''  # The label is emitted at its content panel instead.
        children = self.render(props.get('children'), depth + 1, labels)
        cls = props.get('className', '')
        if tag == 'pre' or (tag.startswith('$') and 'shiki' in cls):
            return self.code_block(BeautifulSoup(children, 'html.parser').get_text())
        if tag.startswith('$'):
            tag = 'a' if props.get('href') else 'div'
        if tag not in {'article', 'div', 'span', 'p', 'a', 'strong', 'em', 'b', 'i',
                       'ul', 'ol', 'li', 'table', 'thead', 'tbody', 'tr', 'th', 'td',
                       'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'code', 'blockquote',
                       'details', 'summary', 'br', 'hr', 'button'}:
            tag = 'div'
        attrs = ''
        if tag == 'a' and props.get('href'):
            attrs = ' href="' + html.escape(urljoin(self.url, props['href']), quote=True) + '"'
        if tag == 'span' and ('font-mono' in cls or 'text-fd-muted-foreground px-2' in cls):
            children += ' '
        # Retain the labels of hidden model/media/status tabs along with their content.
        label = (labels or {}).get(value, value)
        heading = ''
        if isinstance(label, str) and (not label.isdecimal() or re.fullmatch(r'[1-5][0-9]{2}', label)):
            heading = '<h3>' + html.escape(label) + '</h3>'
        return heading + '<' + tag + attrs + '>' + children + '</' + tag + '>'

    def expand_schema(self, value, refs, stack=(), depth=0):
        if depth > 150:
            raise ValueError('Schema exceeds nesting limit')
        value = self.resolve(value)
        if isinstance(value, dict):
            if '$ref' in value:
                key = value['$ref']
                if key in stack:
                    raise ValueError('Recursive schema reference cannot be expanded')
                target = self.expand_schema(refs[key], refs, stack + (key,), depth + 1)
                return dict(target, **{k: self.expand_schema(v, refs, stack, depth + 1)
                                      for k, v in value.items() if k != '$ref'})
            return {k: self.expand_schema(v, refs, stack, depth + 1) for k, v in value.items()}
        if isinstance(value, list):
            return [self.expand_schema(v, refs, stack, depth + 1) for v in value]
        return value


def extract_page(raw, url):
    parsed = urlsplit(url)
    route = ROUTES.get(parsed.path.rstrip('/').rsplit('/', 1)[-1])
    if parsed.hostname != 'api-docs.siliconflow.cn' or route is None:
        raise ValueError('Unexpected SiliconFlow document URL')
    soup = BeautifulSoup(raw, 'html.parser')
    records = read_records(soup)
    doc = Document(records, url)
    # Select only this operation, not the page shell or unrelated records.
    operations = [x for x in walk(records) if is_element(x) and x[3].get('route') == route
                  and 'examples' in x[3] and 'children' in x[3]]
    if len(operations) != 1:
        raise ValueError('Expected exactly one API document operation')
    operation = operations[0]
    bodies = [x[3] for x in doc.elements(operation) if x[3].get('route') == route
              and x[3].get('method') == 'POST' and 'body' in x[3] and 'references' in x[3]]
    if len(bodies) != 1:
        raise ValueError('Request schema missing or ambiguous')
    schema = doc.expand_schema(bodies[0]['body']['schema'], bodies[0]['references'])
    if not isinstance(schema, dict) or not schema:
        raise ValueError('Empty request schema')
    title = soup.select_one('article h1')
    if title is None:
        raise ValueError('API document title missing')
    rendered = doc.render(operation)
    body = markdownify(rendered, heading_style='ATX', bullets='-', strip=['img'])
    for token, block in doc.blocks.items():
        body = body.replace(token, block)
    body = '# ' + title.get_text(' ', strip=True) + '\n\nPOST `' + route + '`\n\n' + body
    body += '\n\n## 原页面请求 Schema（展开页面内部引用）\n\n'
    body += '以下内容来自同一官方页面的请求定义，保留字段、约束及原文差异；不补造或修正官方字段。\n\n'
    body += fenced(json.dumps(schema, ensure_ascii=False, indent=2), 'json') + '\n'
    links = [{'label': a.get_text(' ', strip=True), 'url': a['href']}
             for a in BeautifulSoup(rendered, 'html.parser').find_all('a', href=True)]
    return body, links
