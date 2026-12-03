# 百度千帆 文档基线

三个协议目录分别保存接口参考及协议专属说明。common为跨协议公共来源，只保存一份；各协议index.json的sources包含应读取的公共来源ID。通过manifest.json解析ID及正文路径，不要只扫描协议目录。

| 目录 | 文件 | 用途 | 适用协议 | 官方来源 |
|---|---|---|---|---|
| chat | [text-reference.md](chat/text-reference.md) | api_reference | chat | [网页](https://cloud.baidu.com/doc/qianfan-api/s/wmwbl48n4) |
| chat | [vision-reference.md](chat/vision-reference.md) | api_reference | chat | [网页](https://cloud.baidu.com/doc/qianfan-api/s/ymwbl48ky) |
| responses | [create.md](responses/create.md) | api_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/dmwbl48vd) |
| responses | [response-object.md](responses/response-object.md) | api_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/pmwbl48ta) |
| responses | [retrieve.md](responses/retrieve.md) | api_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/tmwbl48q1) |
| responses | [input-items.md](responses/input-items.md) | api_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/emwbl4911) |
| responses | [delete.md](responses/delete.md) | api_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/Ymwbl48ru) |
| responses | [streaming.md](responses/streaming.md) | streaming_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk) |
| responses | [candidate-create-a.md](responses/candidate-create-a.md) | candidate | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/omwbqlrbd) |
| responses | [candidate-create-b.md](responses/candidate-create-b.md) | candidate | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/Pmwbk7e69) |
| responses | [candidate-object.md](responses/candidate-object.md) | candidate | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/6mwbqlfvg) |
| responses | [candidate-stream.md](responses/candidate-stream.md) | candidate | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/smwbqlg4b) |
| anthropic | [intl-compatibility-guide.md](anthropic/intl-compatibility-guide.md) | candidate | anthropic | [网页](https://intl.cloud.baidu.com/en/doc/qianfan/s/tmv7krpfw) |
| anthropic | [cn-compatibility-guide.md](anthropic/cn-compatibility-guide.md) | compatibility_guide | anthropic | [网页](https://cloud.baidu.com/doc/qianfan-docs/s/6mh3e6gjp) |
| responses | [usage-guide.md](responses/usage-guide.md) | compatibility_guide | responses | [网页](https://cloud.baidu.com/doc/qianfan-docs/s/4mi400l1m) |

正文通过下载检查不等于字段完整性已经核验。公共文档中各章节适用范围以原文为准，不能把某协议的行为推广到全部协议。
