# 火山方舟 文档基线

三个协议目录分别保存接口参考及协议专属说明。common为跨协议公共来源，只保存一份；各协议index.json的sources包含应读取的公共来源ID。通过manifest.json解析ID及正文路径，不要只扫描协议目录。

| 目录 | 文件 | 用途 | 适用协议 | 官方来源 |
|---|---|---|---|---|
| chat | [chat-api.md](chat/chat-api.md) | api_reference | chat | [网页](https://docs.volcengine.com/docs/ark/chat-api?lang=zh) |
| anthropic | [messages-api.md](anthropic/messages-api.md) | api_reference | anthropic | [网页](https://docs.volcengine.com/docs/ark/messages-api?lang=zh) |
| anthropic | [messages-count-tokens-api.md](anthropic/messages-count-tokens-api.md) | api_reference | anthropic | [网页](https://docs.volcengine.com/docs/ark/messages-count-tokens-api?lang=zh) |
| responses | [create-model-responses-api.md](responses/create-model-responses-api.md) | api_reference | responses | [网页](https://docs.volcengine.com/docs/ark/create-model-responses-api?lang=zh) |
| responses | [list-model-responses-api.md](responses/list-model-responses-api.md) | api_reference | responses | [网页](https://docs.volcengine.com/docs/ark/list-model-responses-api?lang=zh) |
| responses | [get-response-context-api.md](responses/get-response-context-api.md) | api_reference | responses | [网页](https://docs.volcengine.com/docs/ark/get-response-context-api?lang=zh) |
| responses | [delete-model-responses-api.md](responses/delete-model-responses-api.md) | api_reference | responses | [网页](https://docs.volcengine.com/docs/ark/delete-model-responses-api?lang=zh) |
| responses | [response-lifecycle.md](responses/response-lifecycle.md) | streaming_reference | responses | [网页](https://docs.volcengine.com/docs/ark/response-lifecycle?lang=zh) |
| responses | [output-and-text.md](responses/output-and-text.md) | streaming_reference | responses | [网页](https://docs.volcengine.com/docs/ark/output-and-text?lang=zh) |
| responses | [streaming-responses-tools.md](responses/streaming-responses-tools.md) | streaming_reference | responses | [网页](https://docs.volcengine.com/docs/ark/streaming-responses-tools?lang=zh) |
| responses | [audio-and-errors.md](responses/audio-and-errors.md) | streaming_reference | responses | [网页](https://docs.volcengine.com/docs/ark/audio-and-errors?lang=zh) |
| responses | [migration-guide.md](responses/migration-guide.md) | compatibility_guide | responses | [网页](https://docs.volcengine.com/docs/ark/responses-api-migration?lang=zh) |

正文通过下载检查不等于字段完整性已经核验。公共文档中各章节适用范围以原文为准，不能把某协议的行为推广到全部协议。
