# 八厂商协议文档与官方 Markdown 入口

更新日期：2026-12-03。当前逐厂商人工复核，先核对华为；其余七家为原始来源清单，尚未完成本轮下载方式复核。

> 官方网页存在、官方 MD 入口存在、当前网络能自动下载、字段完整性通过，是四个不同状态。不要互相替代。

本清单替代 OFFICIAL_DOC_URLS.txt。原采集配置含62条来源；本次新定位华为 Responses，作为第63条待复核来源列在这里。采集配置和历史快照尚未因此自动改写。

## 华为云 MaaS — 本轮复核

- 官方产品索引：[MaaS llms.txt](https://support.huaweicloud.com/maas/llms.txt)
- 官方操作说明：[llms.txt 与 Markdown 使用指导](https://support.huaweicloud.com/llms-pcre/zh-cn_topic_0000002728977318.html?product=swr)
- 官方说明的人工入口：页面右上角“复制页面”下拉菜单 → “打开 Markdown 链接”或“复制页面 Markdown 内容”。具体页面是否显示该菜单，待用户实际查看。
- V1按本项目约定排除；V2和OpenAI兼容分别保留。

| 协议/变体 | 官网网页 | 官方 Markdown | 已核实情况 | 人工复核 |
|---|---|---|---|---|
| Chat：MaaS标准API V2 | [网页](https://support.huaweicloud.com/model-call-maas/model-call-019.html) | [下载/查看MD](https://support.huaweicloud.com/model-call-maas/model-call-019.md) | 官方索引列明；网页阅读服务读到 text/markdown 正文；Python直连403 | 待用户复核 |
| Chat：OpenAI兼容接口 | [网页](https://support.huaweicloud.com/model-call-maas/model-call-021.html) | [下载/查看MD](https://support.huaweicloud.com/model-call-maas/model-call-021.md) | 官方索引列明；网页阅读服务读到 text/markdown 正文；Python直连403 | 待用户复核 |
| Anthropic兼容接口 | [网页](https://support.huaweicloud.com/model-call-maas/model-call-022.html) | [下载/查看MD](https://support.huaweicloud.com/model-call-maas/model-call-022.md) | 官方索引列明；网页阅读服务读到 text/markdown 正文；Python直连403 | 待用户复核 |
| Responses API | [网页](https://support.huaweicloud.com/model-call-maas/model-call-036.html) | [下载/查看MD](https://support.huaweicloud.com/model-call-maas/model-call-036.md) | 官方索引列明MD；用户确认浏览器可见 Responses API；采集环境直连403 | 用户已确认可打开，完整性待复核 |

**纠正：此前“华为 Responses 尚未定位”的记录已过时。** 本轮从官方产品索引定位到 `model-call-036`，HTML页明确是 Responses API 参考。MD链接由官方索引给出，不是仅凭后缀猜测。

复核重点：四个入口是否为预期接口版本；MD是否能打开/下载；参数表、嵌套字段和流式说明是否齐全。前三份MD已被阅读服务识别为Markdown，但本轮尚未完成逐字段与HTML对照。

最近下载实测：四个MD地址在当前采集执行环境的Python请求均返回HTTP 403，直接下载成功0/4；`036.md`另用curl复测也是403。这个结果只说明当前执行环境未下载成功，不否定用户浏览器可以访问，也不表示官方缺少MD文档。

## 其余厂商 — 按顺序逐家复核

### 火山方舟

本轮人工复核：尚未开始。

#### Chat Completions

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `chat-api` | 接口参考 | [网页](https://docs.volcengine.com/docs/ark/chat-api?lang=zh) | 待核验，不预判没有官方MD |

#### Anthropic Messages

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `messages-api` | 接口参考 | [网页](https://docs.volcengine.com/docs/ark/messages-api?lang=zh) | 待核验，不预判没有官方MD |
| `messages-count-tokens-api` | 接口参考 | [网页](https://docs.volcengine.com/docs/ark/messages-count-tokens-api?lang=zh) | 待核验，不预判没有官方MD |

#### Responses API

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `create-model-responses-api` | 接口参考 | [网页](https://docs.volcengine.com/docs/ark/create-model-responses-api?lang=zh) | 待核验，不预判没有官方MD |
| `list-model-responses-api` | 接口参考 | [网页](https://docs.volcengine.com/docs/ark/list-model-responses-api?lang=zh) | 待核验，不预判没有官方MD |
| `get-response-context-api` | 接口参考 | [网页](https://docs.volcengine.com/docs/ark/get-response-context-api?lang=zh) | 待核验，不预判没有官方MD |
| `delete-model-responses-api` | 接口参考 | [网页](https://docs.volcengine.com/docs/ark/delete-model-responses-api?lang=zh) | 待核验，不预判没有官方MD |
| `response-lifecycle` | 流式参考 | [网页](https://docs.volcengine.com/docs/ark/response-lifecycle?lang=zh) | 待核验，不预判没有官方MD |
| `output-and-text` | 流式参考 | [网页](https://docs.volcengine.com/docs/ark/output-and-text?lang=zh) | 待核验，不预判没有官方MD |
| `streaming-responses-tools` | 流式参考 | [网页](https://docs.volcengine.com/docs/ark/streaming-responses-tools?lang=zh) | 待核验，不预判没有官方MD |
| `audio-and-errors` | 流式参考 | [网页](https://docs.volcengine.com/docs/ark/audio-and-errors?lang=zh) | 待核验，不预判没有官方MD |
| `migration-guide` | 兼容指南 | [网页](https://docs.volcengine.com/docs/ark/responses-api-migration?lang=zh) | 待核验，不预判没有官方MD |

### DeepSeek

本轮人工复核：尚未开始。

#### Chat Completions

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `reference` | 接口参考 | [网页](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion/) | 待核验，不预判没有官方MD |
| `thinking_mode` | 能力指南 | [网页](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode/) | 待核验，不预判没有官方MD |
| `tool_calls` | 能力指南 | [网页](https://api-docs.deepseek.com/zh-cn/guides/tool_calls/) | 待核验，不预判没有官方MD |
| `json_mode` | 能力指南 | [网页](https://api-docs.deepseek.com/zh-cn/guides/json_mode/) | 待核验，不预判没有官方MD |
| `kv_cache` | 能力指南 | [网页](https://api-docs.deepseek.com/zh-cn/guides/kv_cache/) | 待核验，不预判没有官方MD |

#### Anthropic Messages

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `reference` | 接口参考 | [网页](https://api-docs.deepseek.com/zh-cn/api/create-message/) | 待核验，不预判没有官方MD |
| `compatibility-guide` | 兼容指南 | [网页](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api/) | 待核验，不预判没有官方MD |

#### Responses API

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `reference` | 接口参考 | [网页](https://api-docs.deepseek.com/zh-cn/api/create-response/) | 待核验，不预判没有官方MD |
| `compatibility-guide` | 兼容指南 | [网页](https://api-docs.deepseek.com/zh-cn/guides/responses_api/) | 待核验，不预判没有官方MD |

### 智谱开放平台

本轮人工复核：尚未开始。

#### Chat Completions

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `compatibility-guide` | 兼容指南 | [网页](https://docs.bigmodel.cn/cn/guide/develop/openai/introduction) | [MD](https://docs.bigmodel.cn/cn/guide/develop/openai/introduction.md)（原配置已使用，本轮待逐页复核） |
| `reference` | 接口参考 | [网页](https://docs.bigmodel.cn/api-reference/模型-api/对话补全) | [MD](https://docs.bigmodel.cn/api-reference/模型-api/对话补全.md)（原配置已使用，本轮待逐页复核） |

#### Anthropic Messages

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `compatibility-guide` | 兼容指南 | [网页](https://docs.bigmodel.cn/cn/guide/develop/claude/introduction) | [MD](https://docs.bigmodel.cn/cn/guide/develop/claude/introduction.md)（原配置已使用，本轮待逐页复核） |

#### Responses API

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `compatibility-guide` | 兼容指南 | [网页](https://docs.bigmodel.cn/cn/guide/develop/responses/introduction) | [MD](https://docs.bigmodel.cn/cn/guide/develop/responses/introduction.md)（原配置已使用，本轮待逐页复核） |
| `create` | 接口参考 | [网页](https://docs.bigmodel.cn/api-reference/response/创建-response) | [MD](https://docs.bigmodel.cn/api-reference/response/创建-response.md)（原配置已使用，本轮待逐页复核） |
| `retrieve` | 接口参考 | [网页](https://docs.bigmodel.cn/api-reference/response/查询-response) | [MD](https://docs.bigmodel.cn/api-reference/response/查询-response.md)（原配置已使用，本轮待逐页复核） |
| `input-items` | 接口参考 | [网页](https://docs.bigmodel.cn/api-reference/response/查询输入项列表) | [MD](https://docs.bigmodel.cn/api-reference/response/查询输入项列表.md)（原配置已使用，本轮待逐页复核） |
| `delete` | 接口参考 | [网页](https://docs.bigmodel.cn/api-reference/response/删除-response) | [MD](https://docs.bigmodel.cn/api-reference/response/删除-response.md)（原配置已使用，本轮待逐页复核） |

### 阿里云百炼

本轮人工复核：尚未开始。

#### Chat Completions

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `qwen-api-via-openai-chat-completions` | 接口参考 | [网页](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-chat-completions) | 待核验，不预判没有官方MD |

#### Anthropic Messages

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `anthropic-api-messages` | 接口参考 | [网页](https://help.aliyun.com/zh/model-studio/anthropic-api-messages) | 待核验，不预判没有官方MD |

#### Responses API

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `qwen-api-via-openai-responses` | 接口参考 | [网页](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-responses) | 待核验，不预判没有官方MD |
| `retrieve-a-response` | 接口参考 | [网页](https://help.aliyun.com/zh/model-studio/retrieve-a-response) | 待核验，不预判没有官方MD |
| `delete-a-response` | 接口参考 | [网页](https://help.aliyun.com/zh/model-studio/delete-a-response) | 待核验，不预判没有官方MD |
| `list-input-items` | 接口参考 | [网页](https://help.aliyun.com/zh/model-studio/list-input-items) | 待核验，不预判没有官方MD |
| `compatibility-guide` | 兼容指南 | [网页](https://help.aliyun.com/zh/model-studio/compatibility-with-openai-responses-api) | 待核验，不预判没有官方MD |

### 百度千帆

本轮人工复核：尚未开始。

#### Chat Completions

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `text-reference` | 接口参考 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/wmwbl48n4) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `vision-reference` | 接口参考 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/ymwbl48ky) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |

#### Anthropic Messages

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `intl-compatibility-guide` | 候选/别名 | [网页](https://intl.cloud.baidu.com/en/doc/qianfan/s/tmv7krpfw) | 待核验，不预判没有官方MD |
| `cn-compatibility-guide` | 兼容指南 | [网页](https://cloud.baidu.com/doc/qianfan-docs/s/6mh3e6gjp) | 待核验，不预判没有官方MD |

#### Responses API

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `create` | 接口参考 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/dmwbl48vd) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `response-object` | 接口参考 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/pmwbl48ta) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `retrieve` | 接口参考 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/tmwbl48q1) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `input-items` | 接口参考 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/emwbl4911) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `delete` | 接口参考 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/Ymwbl48ru) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `streaming` | 流式参考 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `candidate-create-a` | 候选/别名 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/omwbqlrbd) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `candidate-create-b` | 候选/别名 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/Pmwbk7e69) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `candidate-object` | 候选/别名 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/6mwbqlfvg) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `candidate-stream` | 候选/别名 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/smwbqlg4b) | 待核验，不预判没有官方MD；创建响应页已确认有 API_DOC_DATA 参数JSON，其他页待逐页确认 |
| `usage-guide` | 兼容指南 | [网页](https://cloud.baidu.com/doc/qianfan-docs/s/4mi400l1m) | 待核验，不预判没有官方MD |

### 天翼云星辰TokenHub

本轮人工复核：尚未开始。

#### Chat Completions

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `reference` | 接口参考 | [网页](https://www.ctyun.cn/document/11061839/11099156) | 待核验，不预判没有官方MD |
| `errors` | 错误说明 | [网页](https://www.ctyun.cn/document/11061839/11099345) | 待核验，不预判没有官方MD |

#### Anthropic Messages

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `reference` | 接口参考 | [网页](https://www.ctyun.cn/document/11061839/11099117) | 待核验，不预判没有官方MD |
| `errors` | 错误说明 | [网页](https://www.ctyun.cn/document/11061839/11099345) | 待核验，不预判没有官方MD |

#### Responses API

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `reference` | 接口参考 | [网页](https://www.ctyun.cn/document/11061839/11101268) | 待核验，不预判没有官方MD |
| `errors` | 错误说明 | [网页](https://www.ctyun.cn/document/11061839/11099345) | 待核验，不预判没有官方MD |

### 硅基流动

本轮人工复核：尚未开始。

#### Chat Completions

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `reference` | 接口参考 | [网页](https://api-docs.siliconflow.cn/docs/api/chat-completions-post) | 待核验，不预判没有官方MD |

#### Anthropic Messages

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| `reference` | 接口参考 | [网页](https://api-docs.siliconflow.cn/docs/api/messages-post) | 待核验，不预判没有官方MD |

#### Responses API

| 页面 | 类型 | 官网网页 | 官方 MD / 原生来源状态 |
|---|---|---|---|
| 尚未定位明确文档 | — | — | 不等于不支持；待继续核验 |

