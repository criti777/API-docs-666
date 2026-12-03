import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills/collect-model-api-docs/scripts'))
import collect
from siliconflow_page import extract_page, Document

URL = 'https://api-docs.siliconflow.cn/docs/api/chat-completions-post'


def element(tag, children=None, **props):
    return ['$', tag, None, dict(props, children=children)]


def fixture(broken_ref=False):
    schema = {'type': 'object', 'properties': {
        'messages': {'type': 'array', 'minItems': 1, 'maxItems': 10,
                     'items': {'type': 'object', 'properties': {'role': {'type': 'string', 'enum': ['user', 'assistant']}},
                               'required': ['role']}},
        'alias': {'$ref': 'msg'}}, 'required': ['messages']}
    records = {
        'a': element('$Lcomponent', ['$Lb', '$Lc', '$Ld'], route='/chat/completions', examples=[]),
        'b': element('$Lrequest', route='/chat/completions', method='POST',
                     body={'schema': schema}, references={'msg': '$missing' if broken_ref else '$b:props:body:schema:properties:messages'}),
        'c': element('section', [element('h2', 'Response Body'),
                                element('$Ltabs', element('$Lcode', code='$e'), value='text/event-stream')]),
        'd': element('$Lfold', ['$Lf', element('pre', element('code', 'example code'))]),
        'f': element('p', 'NESTED_FIELD_DESCRIPTION'),
        '9': element('nav', 'UNRELATED_NAVIGATION'),
        '8': element('$Lother', 'UNRELATED_OTHER_API', route='/models', examples=[]),
    }
    text = '中文流式字段\n```json\n{"delta": "keep me"}\n```\n7:{"not_a_record":true}\n'
    stream = ':HL["site.css","style"]\n'
    stream += ''.join(k + ':' + json.dumps(v, ensure_ascii=False) + '\n' for k, v in records.items())
    stream += 'e:T' + format(len(text.encode()), 'x') + ',' + text
    stream += '7:' + json.dumps('UNRELATED_SITE_CONFIGURATION') + '\n'
    # Split the transport across arbitrary positions, including inside records.
    pieces = [stream[:37], stream[37:119], stream[119:]]
    scripts = ''.join('<script>self.__next_f.push(' + json.dumps([1, x], ensure_ascii=False) + ')</script>' for x in pieces)
    return ('<html><body><article><h1>Fixture API</h1><p>STATIC_ONLY_UNEXPANDED</p></article>' +
            '<script>window.unrelated = "UNRELATED_SCRIPT"</script>' + scripts + '</body></html>').encode()


class SiliconFlowPageTests(unittest.TestCase):
    def test_custom_links_and_nested_tab_labels_are_preserved(self):
        def tabs(names, content):
            triggers = element('$Llist', [element('$Ltrigger', name, value=str(i)) for i, name in enumerate(names)])
            panels = [element('$Lpanel', child, value=str(i)) for i, child in enumerate(content)]
            return element('$Ltabs', [triggers, *panels], defaultValue='0')
        nested = tabs(['Text', 'Image'], ['TEXT_BODY', 'IMAGE_BODY'])
        tree = tabs(['LLM', 'VLM'], ['LLM_BODY', nested])
        doc = Document({}, URL)
        rendered = doc.render(tree)
        self.assertIn('<h3>LLM</h3>', rendered)
        self.assertIn('<h3>VLM</h3>', rendered)
        self.assertIn('<h3>Image</h3>', rendered)
        self.assertLess(rendered.index('<h3>VLM</h3>'), rendered.index('IMAGE_BODY'))
        link = doc.render(element('$Llink', 'Official guide', href='/docs/guide'))
        self.assertIn('href="https://api-docs.siliconflow.cn/docs/guide"', link)
        example = doc.render(element('$Lpanel', element('$Lcode', source='curl example'), value='cURL-Vision'))
        self.assertIn('<h3>cURL-Vision</h3>', example)

    def test_operation_scope_expands_hidden_content_and_request_constraints(self):
        body, _ = extract_page(fixture(), URL)
        for marker in ('NESTED_FIELD_DESCRIPTION', '中文流式字段', 'text/event-stream',
                       '"minItems": 1', '"maxItems": 10', '"required"', '"role"'):
            self.assertIn(marker, body.replace('\\_', '_'))
        for unwanted in ('UNRELATED_', 'STATIC_ONLY_UNEXPANDED', 'self.__next_f', '$b:props:', '"$ref"'):
            self.assertNotIn(unwanted, body.replace('\\_', '_'))
        self.assertIn('7:{"not_a_record":true}', body)
        self.assertIn('````\n中文流式字段', body)

    def test_missing_page_data_is_a_failure_not_static_fallback(self):
        with self.assertRaisesRegex(ValueError, 'page data is missing'):
            extract_page(b'<article><h1>API</h1><p>messages model</p></article>', URL)

    def test_unresolved_schema_reference_fails(self):
        with self.assertRaises((ValueError, KeyError, TypeError)):
            extract_page(fixture(broken_ref=True), URL)

    def test_wrong_domain_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Unexpected SiliconFlow'):
            extract_page(fixture(), URL.replace('api-docs.siliconflow.cn', 'example.org'))

    def test_broken_page_does_not_produce_successful_body(self):
        reg = {'vendors': {'siliconflow': 'SiliconFlow'}, 'gaps': [], 'sources': [{
            'source_id': 'siliconflow.chat.reference', 'vendor': 'siliconflow', 'protocol': 'chat',
            'page_id': 'reference', 'url': URL, 'format': 'html', 'selector': 'article',
            'extractor': 'siliconflow_page', 'required_markers': ['model', 'messages']}]}
        raw = b'<article><h1>API</h1>' + b'model messages ' * 100 + b'</article>'
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / 'new-run'
            with patch.object(collect, 'read_url', return_value=(raw, URL, 200, {})):
                manifest = collect.run(reg, output)
            self.assertEqual(manifest['counts']['failed'], 1)
            self.assertFalse((output / 'siliconflow/chat/reference.md').exists())
            self.assertIn('page data is missing', manifest['documents'][0]['error'])


if __name__ == '__main__':
    unittest.main()
