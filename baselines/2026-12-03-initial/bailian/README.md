# 阿里云百炼 文档基线

三个协议目录分别保存接口参考及协议专属说明。common为跨协议公共来源，只保存一份；各协议index.json的sources包含应读取的公共来源ID。通过manifest.json解析ID及正文路径，不要只扫描协议目录。

| 目录 | 文件 | 用途 | 适用协议 | 官方来源 |
|---|---|---|---|---|
| chat | [qwen-api-via-openai-chat-completions.md](chat/qwen-api-via-openai-chat-completions.md) | api_reference | chat | [网页](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-chat-completions) |
| anthropic | [anthropic-api-messages.md](anthropic/anthropic-api-messages.md) | api_reference | anthropic | [网页](https://help.aliyun.com/zh/model-studio/anthropic-api-messages) |
| responses | [qwen-api-via-openai-responses.md](responses/qwen-api-via-openai-responses.md) | api_reference | responses | [网页](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-responses) |
| responses | [retrieve-a-response.md](responses/retrieve-a-response.md) | api_reference | responses | [网页](https://help.aliyun.com/zh/model-studio/retrieve-a-response) |
| responses | [delete-a-response.md](responses/delete-a-response.md) | api_reference | responses | [网页](https://help.aliyun.com/zh/model-studio/delete-a-response) |
| responses | [list-input-items.md](responses/list-input-items.md) | api_reference | responses | [网页](https://help.aliyun.com/zh/model-studio/list-input-items) |
| responses | [compatibility-guide.md](responses/compatibility-guide.md) | compatibility_guide | responses | [网页](https://help.aliyun.com/zh/model-studio/compatibility-with-openai-responses-api) |

正文通过下载检查不等于字段完整性已经核验。公共文档中各章节适用范围以原文为准，不能把某协议的行为推广到全部协议。
