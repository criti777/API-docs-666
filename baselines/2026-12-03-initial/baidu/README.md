# 百度千帆 文档基线

三个协议目录分别保存接口参考及协议专属说明。common为跨协议公共来源，只保存一份；各协议index.json的sources包含应读取的公共来源ID。通过manifest.json解析ID及正文路径，不要只扫描协议目录。

| 目录 | 文件 | 用途 | 适用协议 | 官方来源 |
|---|---|---|---|---|
| chat | [text-reference.md](chat/text-reference.md) | api_reference | chat | [网页](https://cloud.baidu.com/doc/qianfan-api/s/wmwbl48n4) |
| responses | [create.md](responses/create.md) | api_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/dmwbl48vd) |
| responses | [response-object.md](responses/response-object.md) | api_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/pmwbl48ta) |
| responses | [retrieve.md](responses/retrieve.md) | api_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/tmwbl48q1) |
| responses | [input-items.md](responses/input-items.md) | api_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/emwbl4911) |
| responses | [delete.md](responses/delete.md) | api_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/Ymwbl48ru) |
| responses | [streaming.md](responses/streaming.md) | streaming_reference | responses | [网页](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk) |
| responses | [usage-guide.md](responses/usage-guide.md) | compatibility_guide | responses | [网页](https://cloud.baidu.com/doc/qianfan-docs/s/4mi400l1m) |

## 暂不采集的来源

| 来源 | 原因 |
|---|---|
| [vision-reference](https://cloud.baidu.com/doc/qianfan-api/s/ymwbl48ky) | 用户限定Chat仅文本生成。 |
| [candidate-create-a](https://cloud.baidu.com/doc/qianfan-api/s/omwbqlrbd) | 参数JSON与主入口相同，仅保留别名。 |
| [candidate-create-b](https://cloud.baidu.com/doc/qianfan-api/s/Pmwbk7e69) | 参数JSON与主入口相同，仅保留别名。 |
| [candidate-object](https://cloud.baidu.com/doc/qianfan-api/s/6mwbqlfvg) | 参数JSON与主入口相同，仅保留别名。 |
| [candidate-stream](https://cloud.baidu.com/doc/qianfan-api/s/smwbqlg4b) | 参数JSON与主入口相同，仅保留别名。 |
| [intl-compatibility-guide](https://intl.cloud.baidu.com/en/doc/qianfan/s/tmv7krpfw) | 用户确认：未找到完整Anthropic API字段规范，指南不作为接口参考。 |
| [cn-compatibility-guide](https://cloud.baidu.com/doc/qianfan-docs/s/6mh3e6gjp) | 用户确认：未找到完整Anthropic API字段规范，指南不作为接口参考。 |

正文通过下载检查不等于字段完整性已经核验。公共文档中各章节适用范围以原文为准，不能把某协议的行为推广到全部协议。
