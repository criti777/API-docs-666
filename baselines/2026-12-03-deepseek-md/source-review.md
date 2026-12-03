# 官方 API 文档采集基线

采集批次：2026-12-03-deepseek-md；完成时间：2026-12-03T11:52:42.606675+00:00

本报告只说明官方来源及采集状态，不判断厂商协议兼容性。fetched 表示正文通过基础检测，不等于完整性已经人工核验。

| 厂商 | Chat | Anthropic | Responses |
|---|---|---|---|
| DeepSeek | 3/3 页已抓取 | 4/4 页已抓取 | 4/4 页已抓取 |

## DeepSeek

| 协议 | 页面 | 角色 / 变体 | 状态 | 官方 URL |
|---|---|---|---|---|
| chat | api | api_reference / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion/) |
| responses | api | api_reference / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/api/create-response/) |
| anthropic | api | api_reference / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/api/create-message/) |
| responses | compatibility | compatibility_guide / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/guides/responses_api/) |
| anthropic | compatibility | compatibility_guide / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api/) |
| common | thinking-mode | capability_guide / cross-protocol | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode/) |
| common | tool-calls | capability_guide / cross-protocol | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/guides/tool_calls/) |

## 待确认与范围说明


## 交给第二个 skill 的文件

`manifest.json` 是入口。读取其中的 source_id、variant、role、scope、locale、body_path、哈希、抓取状态、review_status 和 gaps，再读取对应正文。未抓取成功、候选来源和未完成完整性复核的项目必须显式处理，不能推断为不支持。
