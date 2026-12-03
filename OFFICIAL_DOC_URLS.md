# 官方 API 文档采集来源清单

本文件依据当前 Skill 的 [`references/sources.json`](skills/collect-model-api-docs/references/sources.json) 整理，展示实际采集范围、下载地址和保存位置。配置是唯一采集依据；修改配置后须同步更新本清单。

本次更新只对齐配置，没有重新验证所有官网地址，也不将历史下载成功记录作为当前可用性或完整性保证。每次运行的实际结果以该批次 `manifest.json` 和 `report.md` 为准。

## 当前范围

共 **52 条采集来源**：38 条官方 Markdown、14 条 HTML。公共文档只保存一份，通过 `applies_to` 关联协议。

| 厂商 | Chat | Anthropic | Responses | 公共文档 | 合计 |
|---|---:|---:|---:|---:|---:|
| 华为云 MaaS | 2 | 1 | 1 | 0 | 4 |
| 火山方舟 | 1 | 2 | 9 | 0 | 12 |
| DeepSeek | 1 | 2 | 2 | 2 | 7 |
| 智谱开放平台 | 2 | 1 | 5 | 0 | 8 |
| 阿里云百炼 | 1 | 1 | 5 | 0 | 7 |
| 百度千帆 | 1 | 0 | 7 | 0 | 8 |
| 天翼云星辰TokenHub | 1 | 1 | 1 | 1 | 4 |
| 硅基流动 | 1 | 1 | 0 | 0 | 2 |

表中三个协议列仅统计各自目录中的文档；公共文档另列，不重复计数。HTML 来源由采集器提取正文并转换为 Markdown，不能称为官方原生 Markdown。

## 逐条来源

保存路径均相对于本次 `--output` 指定的结果目录。

### 华为云 MaaS

| 来源 ID | 协议 / 适用范围 | 实际下载 URL | 来源格式 | 保存路径 |
|---|---|---|---|---|
| `huawei.chat.v2-reference` | chat | [官方来源](https://support.huaweicloud.com/model-call-maas/model-call-019.md) | 官方 Markdown | `huawei/chat/v2-reference.md` |
| `huawei.chat.openai-reference` | chat | [官方来源](https://support.huaweicloud.com/model-call-maas/model-call-021.md) | 官方 Markdown | `huawei/chat/openai-reference.md` |
| `huawei.anthropic.messages-reference` | anthropic | [官方来源](https://support.huaweicloud.com/model-call-maas/model-call-022.md) | 官方 Markdown | `huawei/anthropic/messages-reference.md` |
| `huawei.responses.reference` | responses | [官方来源](https://support.huaweicloud.com/model-call-maas/model-call-036.md) | 官方 Markdown | `huawei/responses/reference.md` |

### 火山方舟

| 来源 ID | 协议 / 适用范围 | 实际下载 URL | 来源格式 | 保存路径 |
|---|---|---|---|---|
| `volcengine.chat.chat-api` | chat | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/chat-api.md) | 官方 Markdown | `volcengine/chat/chat-api.md` |
| `volcengine.anthropic.messages-api` | anthropic | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/messages-api.md) | 官方 Markdown | `volcengine/anthropic/messages-api.md` |
| `volcengine.anthropic.messages-count-tokens-api` | anthropic | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/messages-count-tokens-api.md) | 官方 Markdown | `volcengine/anthropic/messages-count-tokens-api.md` |
| `volcengine.responses.create-model-responses-api` | responses | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/create-model-responses-api.md) | 官方 Markdown | `volcengine/responses/create-model-responses-api.md` |
| `volcengine.responses.list-model-responses-api` | responses | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/list-model-responses-api.md) | 官方 Markdown | `volcengine/responses/list-model-responses-api.md` |
| `volcengine.responses.get-response-context-api` | responses | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/get-response-context-api.md) | 官方 Markdown | `volcengine/responses/get-response-context-api.md` |
| `volcengine.responses.delete-model-responses-api` | responses | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/delete-model-responses-api.md) | 官方 Markdown | `volcengine/responses/delete-model-responses-api.md` |
| `volcengine.responses.response-lifecycle` | responses | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/response-lifecycle.md) | 官方 Markdown | `volcengine/responses/response-lifecycle.md` |
| `volcengine.responses.output-and-text` | responses | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/output-and-text.md) | 官方 Markdown | `volcengine/responses/output-and-text.md` |
| `volcengine.responses.streaming-responses-tools` | responses | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/streaming-responses-tools.md) | 官方 Markdown | `volcengine/responses/streaming-responses-tools.md` |
| `volcengine.responses.audio-and-errors` | responses | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/audio-and-errors.md) | 官方 Markdown | `volcengine/responses/audio-and-errors.md` |
| `volcengine.responses.migration-guide` | responses | [官方来源](https://ark.volcengine.com/region:cn-beijing/docs/responses-api-migration.md) | 官方 Markdown | `volcengine/responses/migration-guide.md` |

### DeepSeek

| 来源 ID | 协议 / 适用范围 | 实际下载 URL | 来源格式 | 保存路径 |
|---|---|---|---|---|
| `deepseek.chat.reference` | chat | [官方来源](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion.md) | 官方 Markdown | `deepseek/chat/api.md` |
| `deepseek.responses.reference` | responses | [官方来源](https://api-docs.deepseek.com/zh-cn/api/create-response.md) | 官方 Markdown | `deepseek/responses/api.md` |
| `deepseek.anthropic.reference` | anthropic | [官方来源](https://api-docs.deepseek.com/zh-cn/api/create-message.md) | 官方 Markdown | `deepseek/anthropic/api.md` |
| `deepseek.responses.compatibility-guide` | responses | [官方来源](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md) | 官方 Markdown | `deepseek/responses/compatibility.md` |
| `deepseek.anthropic.compatibility-guide` | anthropic | [官方来源](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md) | 官方 Markdown | `deepseek/anthropic/compatibility.md` |
| `deepseek.chat.thinking_mode` | common（chat、anthropic、responses） | [官方来源](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode.md) | 官方 Markdown | `deepseek/common/thinking-mode.md` |
| `deepseek.chat.tool_calls` | common（chat、anthropic、responses） | [官方来源](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md) | 官方 Markdown | `deepseek/common/tool-calls.md` |

### 智谱开放平台

| 来源 ID | 协议 / 适用范围 | 实际下载 URL | 来源格式 | 保存路径 |
|---|---|---|---|---|
| `zhipu.chat.compatibility-guide` | chat | [官方来源](https://docs.bigmodel.cn/cn/guide/develop/openai/introduction.md) | 官方 Markdown | `zhipu/chat/compatibility-guide.md` |
| `zhipu.anthropic.compatibility-guide` | anthropic | [官方来源](https://docs.bigmodel.cn/cn/guide/develop/claude/introduction.md) | 官方 Markdown | `zhipu/anthropic/compatibility-guide.md` |
| `zhipu.responses.compatibility-guide` | responses | [官方来源](https://docs.bigmodel.cn/cn/guide/develop/responses/introduction.md) | 官方 Markdown | `zhipu/responses/compatibility-guide.md` |
| `zhipu.chat.reference` | chat | [官方来源](https://docs.bigmodel.cn/api-reference/模型-api/对话补全.md) | 官方 Markdown | `zhipu/chat/reference.md` |
| `zhipu.responses.create` | responses | [官方来源](https://docs.bigmodel.cn/api-reference/response/创建-response.md) | 官方 Markdown | `zhipu/responses/create.md` |
| `zhipu.responses.retrieve` | responses | [官方来源](https://docs.bigmodel.cn/api-reference/response/查询-response.md) | 官方 Markdown | `zhipu/responses/retrieve.md` |
| `zhipu.responses.input-items` | responses | [官方来源](https://docs.bigmodel.cn/api-reference/response/查询输入项列表.md) | 官方 Markdown | `zhipu/responses/input-items.md` |
| `zhipu.responses.delete` | responses | [官方来源](https://docs.bigmodel.cn/api-reference/response/删除-response.md) | 官方 Markdown | `zhipu/responses/delete.md` |

- `zhipu.anthropic.compatibility-guide`：兼容指南，不是完整Messages字段规范。

### 阿里云百炼

| 来源 ID | 协议 / 适用范围 | 实际下载 URL | 来源格式 | 保存路径 |
|---|---|---|---|---|
| `bailian.chat.qwen-api-via-openai-chat-completions` | chat | [官方来源](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-chat-completions.md) | 官方 Markdown | `bailian/chat/qwen-api-via-openai-chat-completions.md` |
| `bailian.anthropic.anthropic-api-messages` | anthropic | [官方来源](https://help.aliyun.com/zh/model-studio/anthropic-api-messages.md) | 官方 Markdown | `bailian/anthropic/anthropic-api-messages.md` |
| `bailian.responses.qwen-api-via-openai-responses` | responses | [官方来源](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-responses.md) | 官方 Markdown | `bailian/responses/qwen-api-via-openai-responses.md` |
| `bailian.responses.retrieve-a-response` | responses | [官方来源](https://help.aliyun.com/zh/model-studio/retrieve-a-response.md) | 官方 Markdown | `bailian/responses/retrieve-a-response.md` |
| `bailian.responses.delete-a-response` | responses | [官方来源](https://help.aliyun.com/zh/model-studio/delete-a-response.md) | 官方 Markdown | `bailian/responses/delete-a-response.md` |
| `bailian.responses.list-input-items` | responses | [官方来源](https://help.aliyun.com/zh/model-studio/list-input-items.md) | 官方 Markdown | `bailian/responses/list-input-items.md` |
| `bailian.responses.compatibility-guide` | responses | [官方来源](https://help.aliyun.com/zh/model-studio/compatibility-with-openai-responses-api.md) | 官方 Markdown | `bailian/responses/compatibility-guide.md` |

### 百度千帆

| 来源 ID | 协议 / 适用范围 | 实际下载 URL | 来源格式 | 保存路径 |
|---|---|---|---|---|
| `baidu.chat.text-reference` | chat | [官方来源](https://cloud.baidu.com/doc/qianfan-api/s/wmwbl48n4) | HTML | `baidu/chat/text-reference.md` |
| `baidu.responses.create` | responses | [官方来源](https://cloud.baidu.com/doc/qianfan-api/s/dmwbl48vd) | HTML | `baidu/responses/create.md` |
| `baidu.responses.response-object` | responses | [官方来源](https://cloud.baidu.com/doc/qianfan-api/s/pmwbl48ta) | HTML | `baidu/responses/response-object.md` |
| `baidu.responses.retrieve` | responses | [官方来源](https://cloud.baidu.com/doc/qianfan-api/s/tmwbl48q1) | HTML | `baidu/responses/retrieve.md` |
| `baidu.responses.input-items` | responses | [官方来源](https://cloud.baidu.com/doc/qianfan-api/s/emwbl4911) | HTML | `baidu/responses/input-items.md` |
| `baidu.responses.delete` | responses | [官方来源](https://cloud.baidu.com/doc/qianfan-api/s/Ymwbl48ru) | HTML | `baidu/responses/delete.md` |
| `baidu.responses.streaming` | responses | [官方来源](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk) | HTML | `baidu/responses/streaming.md` |
| `baidu.responses.usage-guide` | responses | [官方来源](https://cloud.baidu.com/doc/qianfan-docs/s/4mi400l1m) | HTML | `baidu/responses/usage-guide.md` |

### 天翼云星辰TokenHub

| 来源 ID | 协议 / 适用范围 | 实际下载 URL | 来源格式 | 保存路径 |
|---|---|---|---|---|
| `ctyun.chat.reference` | chat | [官方来源](https://www.ctyun.cn/document/11061839/11099156) | HTML | `ctyun/chat/reference.md` |
| `ctyun.anthropic.reference` | anthropic | [官方来源](https://www.ctyun.cn/document/11061839/11099117) | HTML | `ctyun/anthropic/reference.md` |
| `ctyun.responses.reference` | responses | [官方来源](https://www.ctyun.cn/document/11061839/11101268) | HTML | `ctyun/responses/reference.md` |
| `ctyun.chat.errors` | common（chat、anthropic、responses） | [官方来源](https://www.ctyun.cn/document/11061839/11099345) | HTML | `ctyun/common/errors.md` |

### 硅基流动

| 来源 ID | 协议 / 适用范围 | 实际下载 URL | 来源格式 | 保存路径 |
|---|---|---|---|---|
| `siliconflow.chat.reference` | chat | [官方来源](https://api-docs.siliconflow.cn/docs/api/chat-completions-post) | HTML | `siliconflow/chat/reference.md` |
| `siliconflow.anthropic.reference` | anthropic | [官方来源](https://api-docs.siliconflow.cn/docs/api/messages-post) | HTML | `siliconflow/anthropic/reference.md` |

- 两份参考均从同一官方页面内嵌数据还原当前接口的嵌套字段、折叠响应、模型/媒体页签及代码示例，并在原Markdown内保留请求Schema。仅解析数据，不执行网页脚本，不抓取其他页面。


## 未登记文档入口的协议

- **百度千帆 / anthropic**：未找到完整API字段规范；配置教程不采集。
- **硅基流动 / responses**：尚未找到明确官方文档，不等于不支持。

## 采集边界

- 华为保留 Chat V2、OpenAI 兼容版本、Anthropic、Responses 四份官方 MD，排除 V1；访问失败时记录失败，不移除正确来源或改用缓存。
- DeepSeek 两份公共指南和天翼云共用错误说明各保存一次。
- 智谱采集八份 MD，不额外下载 OpenAPI JSON。
- 百度保留文本 Chat 和七份 Responses 文档，维持 HTML 采集；不把含 JSON/HTML 的 `.md` 导出误当纯 Markdown，不采视觉及重复候选。
- 硅基页面结构或内部引用无法解析时明确记为失败，不回退到缺少嵌套字段的静态正文；官网未写的字段或流式事件不补造，下载成功不等于官方规范完整。
- 每批仅输出 `manifest.json`、`report.md` 和厂商正文目录；不生成单篇 meta、协议 index 或原始网页。

详细规则见 [SKILL.md](skills/collect-model-api-docs/SKILL.md)；输出字段见 [contract.md](skills/collect-model-api-docs/references/contract.md)。
