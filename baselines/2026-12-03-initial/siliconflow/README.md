# 硅基流动 文档基线

三个协议目录分别保存接口参考及协议专属说明。common为跨协议公共来源，只保存一份；各协议index.json的sources包含应读取的公共来源ID。通过manifest.json解析ID及正文路径，不要只扫描协议目录。

| 目录 | 文件 | 用途 | 适用协议 | 官方来源 |
|---|---|---|---|---|
| chat | [reference.md](chat/reference.md) | api_reference | chat | [网页](https://api-docs.siliconflow.cn/docs/api/chat-completions-post) |
| anthropic | [reference.md](anthropic/reference.md) | api_reference | anthropic | [网页](https://api-docs.siliconflow.cn/docs/api/messages-post) |

正文通过下载检查不等于字段完整性已经核验。公共文档中各章节适用范围以原文为准，不能把某协议的行为推广到全部协议。
