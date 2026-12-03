# DeepSeek 文档基线

三个协议目录分别保存接口参考及协议专属说明。common为跨协议公共来源，只保存一份；各协议index.json的sources包含应读取的公共来源ID。通过manifest.json解析ID及正文路径，不要只扫描协议目录。

| 目录 | 文件 | 用途 | 适用协议 | 官方来源 |
|---|---|---|---|---|
| chat | [api.md](chat/api.md) | api_reference | chat | [网页](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion/) |
| responses | [api.md](responses/api.md) | api_reference | responses | [网页](https://api-docs.deepseek.com/zh-cn/api/create-response/) |
| anthropic | [api.md](anthropic/api.md) | api_reference | anthropic | [网页](https://api-docs.deepseek.com/zh-cn/api/create-message/) |
| responses | [compatibility.md](responses/compatibility.md) | compatibility_guide | responses | [网页](https://api-docs.deepseek.com/zh-cn/guides/responses_api/) |
| anthropic | [compatibility.md](anthropic/compatibility.md) | compatibility_guide | anthropic | [网页](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api/) |
| common | [thinking-mode.md](common/thinking-mode.md) | capability_guide | chat, anthropic, responses | [网页](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode/) |
| common | [tool-calls.md](common/tool-calls.md) | capability_guide | chat, anthropic, responses | [网页](https://api-docs.deepseek.com/zh-cn/guides/tool_calls/) |

## 暂不采集的来源

| 来源 | 原因 |
|---|---|
| [json_mode](https://api-docs.deepseek.com/zh-cn/guides/json_mode/) | 主要协议说明已被Chat API参考覆盖；暂不纳入常规采集。 |
| [kv_cache](https://api-docs.deepseek.com/zh-cn/guides/kv_cache/) | 缓存统计字段已在API参考中；缓存运行机制暂不在协议字段比较范围。 |

正文通过下载检查不等于字段完整性已经核验。公共文档中各章节适用范围以原文为准，不能把某协议的行为推广到全部协议。
