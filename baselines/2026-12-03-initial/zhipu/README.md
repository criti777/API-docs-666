# 智谱开放平台 文档基线

三个协议目录分别保存接口参考及协议专属说明。common为跨协议公共来源，只保存一份；各协议index.json的sources包含应读取的公共来源ID。通过manifest.json解析ID及正文路径，不要只扫描协议目录。

| 目录 | 文件 | 用途 | 适用协议 | 官方来源 |
|---|---|---|---|---|
| chat | [compatibility-guide.md](chat/compatibility-guide.md) | compatibility_guide | chat | [网页](https://docs.bigmodel.cn/cn/guide/develop/openai/introduction) |
| anthropic | [compatibility-guide.md](anthropic/compatibility-guide.md) | compatibility_guide | anthropic | [网页](https://docs.bigmodel.cn/cn/guide/develop/claude/introduction) |
| responses | [compatibility-guide.md](responses/compatibility-guide.md) | compatibility_guide | responses | [网页](https://docs.bigmodel.cn/cn/guide/develop/responses/introduction) |
| chat | [reference.md](chat/reference.md) | api_reference | chat | [网页](https://docs.bigmodel.cn/api-reference/模型-api/对话补全) |
| responses | [create.md](responses/create.md) | api_reference | responses | [网页](https://docs.bigmodel.cn/api-reference/response/创建-response) |
| responses | [retrieve.md](responses/retrieve.md) | api_reference | responses | [网页](https://docs.bigmodel.cn/api-reference/response/查询-response) |
| responses | [input-items.md](responses/input-items.md) | api_reference | responses | [网页](https://docs.bigmodel.cn/api-reference/response/查询输入项列表) |
| responses | [delete.md](responses/delete.md) | api_reference | responses | [网页](https://docs.bigmodel.cn/api-reference/response/删除-response) |

正文通过下载检查不等于字段完整性已经核验。公共文档中各章节适用范围以原文为准，不能把某协议的行为推广到全部协议。
