# 八厂商协议文档与官方 Markdown 入口

核验日期：2026-12-03（北京时间）。本轮已完成原清单62条来源及新增华为Responses入口的下载方式核查；这是已知页面清单的完整逐条结果，不代表全站所有相关文档已经穷尽。

本清单替代旧版 `OFFICIAL_DOC_URLS.txt`。每家按协议列出官网页面、官方MD或其他原生来源、下载实测结果，方便人工复核。

**DeepSeek已按用户确认切换到7份官方MD及common目录；其余厂商本轮仍是来源复核清单，尚未切换采集入口。历史快照保留原记录。下载成功不等于字段完整性审核通过。**

## 结果总览

| 厂商 | Chat | Anthropic | Responses | 官方MD与替代来源 |
|---|---|---|---|---|
| 华为云 | V2、OpenAI兼容，各1页 | 1页 | 1页，新补入 | 4个官方MD入口；本环境直连403 |
| 火山方舟 | 1页 | Messages、Token计数，2页 | 4份操作参考＋4份流式说明＋迁移指南，9页 | 12/12官方MD下载成功 |
| DeepSeek | 主参考1页 | 参考＋兼容指南，2页 | 参考＋兼容指南，2页 | 加common两页：7份纳入采集；另2份已下载但排除 |
| 智谱 | 参考＋兼容指南，2页 | 兼容指南，1页 | 4份操作参考＋兼容指南，5页 | 8/8官方MD成功；另有2份OpenAPI JSON |
| 百炼 | 1页 | 1页 | 4份操作参考＋兼容指南，5页 | 7/7官方MD下载成功 |
| 百度 | 文本、视觉，2页 | 中国站、国际站指南，2页 | 7份正文入口＋4个重复别名 | 未确认独立MD；参数JSON及指南正文JSON均可获取 |
| 天翼云 | 参考＋共用错误说明 | 参考＋共用错误说明 | 参考＋共用错误说明 | 6条关联、4个唯一网页；详见本节原生正文核验 |
| 硅基流动 | 1页 | 1页 | 当前未定位明确文档 | 未确认原生MD；两页有内嵌请求JSON Schema |

**共找到40个官方MD入口，其中36个已直接下载成功，华为4个在本环境直连受阻。** 63条来源记录中，天翼云错误页重复关联3次，所以是61个不同网页URL；百度还有4个内容重复的不同URL，另行标为别名。这里没有把共享页面或别名当成额外协议。

核验口径：成功的MD均检查HTTP 200、`Content-Type: text/markdown`及正文标题，排除了“URL有.md但返回HTML”的情况。JSON/HTML来源分别标注，不冒充官方Markdown。未定位文档不等于不支持协议。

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

## 火山方舟 — 官方 Markdown 下载已验证

核验日期：2026-12-03。本轮12页均通过Python直接下载，HTTP 200、Content-Type为text/markdown，返回正文标题与官方索引相符；尚未逐字段比对完整性，待用户复核。

- 官方索引：[llms.txt](https://ark.volcengine.com/llms.txt)
- 官方说明：[通过 URL 读取](https://docs.volcengine.com/docs/ark/read-docs-from-urls?lang=zh)、[llms.txt 使用说明](https://docs.volcengine.com/docs/ark/read-ark-docs-with-llms-txt?lang=zh)
- 下载链接直接取自官方索引，位于 `ark.volcengine.com/region:cn-beijing/docs/`。
- 已实测旧文档站的 `https://docs.volcengine.com/docs/ark/chat-api.md?lang=zh` 虽返回HTTP 200，实际为text/html，不是MD下载地址。不能只检查后缀或状态码。
- 本轮更新来源复核清单；采集配置及历史快照仍保留原版本，尚未切换到这些新入口。

#### Chat Completions（1页）

| 文档 | 官网网页 | 官方 Markdown | 下载验证 | 内容复核 |
|---|---|---|---|---|
| 对话(Chat) API | [网页](https://docs.volcengine.com/docs/ark/chat-api?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/chat-api.md) | HTTP 200；text/markdown；144,950字节 | 待用户复核 |

#### Anthropic Messages（2页）

| 文档 | 官网网页 | 官方 Markdown | 下载验证 | 内容复核 |
|---|---|---|---|---|
| 创建 Message | [网页](https://docs.volcengine.com/docs/ark/messages-api?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/messages-api.md) | HTTP 200；text/markdown；35,191字节 | 待用户复核 |
| 统计 Messages 请求 token 数 | [网页](https://docs.volcengine.com/docs/ark/messages-count-tokens-api?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/messages-count-tokens-api.md) | HTTP 200；text/markdown；13,635字节 | 待用户复核 |

#### Responses API（9页）

| 文档 | 官网网页 | 官方 Markdown | 下载验证 | 内容复核 |
|---|---|---|---|---|
| 创建 Response | [网页](https://docs.volcengine.com/docs/ark/create-model-responses-api?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/create-model-responses-api.md) | HTTP 200；text/markdown；211,270字节 | 待用户复核 |
| 查询 Response 详情 | [网页](https://docs.volcengine.com/docs/ark/list-model-responses-api?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/list-model-responses-api.md) | HTTP 200；text/markdown；60,070字节 | 待用户复核 |
| 查询 Response 输入项列表 | [网页](https://docs.volcengine.com/docs/ark/get-response-context-api?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/get-response-context-api.md) | HTTP 200；text/markdown；103,369字节 | 待用户复核 |
| 删除 Response | [网页](https://docs.volcengine.com/docs/ark/delete-model-responses-api?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/delete-model-responses-api.md) | HTTP 200；text/markdown；3,800字节 | 待用户复核 |
| Response 生命周期 | [网页](https://docs.volcengine.com/docs/ark/response-lifecycle?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/response-lifecycle.md) | HTTP 200；text/markdown；345,961字节 | 待用户复核 |
| Output Item 与文本回答 | [网页](https://docs.volcengine.com/docs/ark/output-and-text?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/output-and-text.md) | HTTP 200；text/markdown；96,392字节 | 待用户复核 |
| 工具调用事件 | [网页](https://docs.volcengine.com/docs/ark/streaming-responses-tools?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/streaming-responses-tools.md) | HTTP 200；text/markdown；44,936字节 | 待用户复核 |
| 语音转写与错误事件 | [网页](https://docs.volcengine.com/docs/ark/audio-and-errors?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/audio-and-errors.md) | HTTP 200；text/markdown；6,595字节 | 待用户复核 |
| 迁移至 Responses API | [网页](https://docs.volcengine.com/docs/ark/responses-api-migration?lang=zh) | [MD](https://ark.volcengine.com/region:cn-beijing/docs/responses-api-migration.md) | HTTP 200；text/markdown；25,948字节 | 待用户复核 |

Responses按用途分为：创建/查询详情/查询输入项/删除四份接口参考；生命周期/Output Item与文本/工具调用/语音转写与错误四份流式说明；一份迁移指南。Token计数是Anthropic的配套接口，迁移指南是补充解释，均不等于主生成接口的另一套版本。

## DeepSeek

找到9份官方MD，均已下载验证。用户确认纳入7份，另2份保留来源但退出常规采集。公共指南完整保存一份，不摘录、不拼接。

[查看实际新结构样本](baselines/2026-12-03-deepseek-md/deepseek/README.md)。

### Chat Completions

| 保存路径 | 官网网页 | 官方MD | 用途 |
|---|---|---|---|
| `chat/api.md` | [网页](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion/) | [官方MD](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion.md) | 主接口参考 |

### Anthropic Messages

| 保存路径 | 官网网页 | 官方MD | 用途 |
|---|---|---|---|
| `anthropic/api.md` | [网页](https://api-docs.deepseek.com/zh-cn/api/create-message/) | [官方MD](https://api-docs.deepseek.com/zh-cn/api/create-message.md) | 主接口参考 |
| `anthropic/compatibility.md` | [网页](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api/) | [官方MD](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md) | 协议兼容说明 |

### Responses API

| 保存路径 | 官网网页 | 官方MD | 用途 |
|---|---|---|---|
| `responses/api.md` | [网页](https://api-docs.deepseek.com/zh-cn/api/create-response/) | [官方MD](https://api-docs.deepseek.com/zh-cn/api/create-response.md) | 主接口参考 |
| `responses/compatibility.md` | [网页](https://api-docs.deepseek.com/zh-cn/guides/responses_api/) | [官方MD](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md) | 协议兼容说明 |

### 公共指南（供三个协议引用）

| 保存路径 | 官网网页 | 官方MD | 用途 |
|---|---|---|---|
| `common/thinking-mode.md` | [网页](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode/) | [官方MD](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode.md) | 跨协议思考模式/强度 |
| `common/tool-calls.md` | [网页](https://api-docs.deepseek.com/zh-cn/guides/tool_calls/) | [官方MD](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md) | 跨协议工具调用；含strict约束 |

### 保留来源、暂不采集

| 文档 | 官网网页 | 官方MD | 排除原因 |
|---|---|---|---|
| json_mode | [网页](https://api-docs.deepseek.com/zh-cn/guides/json_mode/) | [官方MD](https://api-docs.deepseek.com/zh-cn/guides/json_mode.md) | 主要协议说明已被Chat API参考覆盖；暂不纳入常规采集。 |
| kv_cache | [网页](https://api-docs.deepseek.com/zh-cn/guides/kv_cache/) | [官方MD](https://api-docs.deepseek.com/zh-cn/guides/kv_cache.md) | 缓存统计字段已在API参考中；缓存运行机制暂不在协议字段比较范围。 |

## 智谱开放平台

8/8官方MD均已直接下载成功，均由[官方llms.txt](https://docs.bigmodel.cn/llms.txt)明确列出。

注意：Anthropic这一页是Claude兼容指南，尚不能认定为独立、完整的Messages字段参考。

另找到两份官方OpenAPI JSON，均HTTP 200、application/json，且成功解析为OpenAPI 3.0.1：

- [Chat等接口OpenAPI](https://docs.bigmodel.cn/openapi/openapi.json)：包括 `/paas/v4/chat/completions`。
- [Responses OpenAPI](https://docs.bigmodel.cn/openapi/openapi-responses.json)：包括创建、查询、删除、输入项。

这两份是补充机器可读来源，不替代兼容指南。

### Chat Completions

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| OpenAI API 兼容 | [网页](https://docs.bigmodel.cn/cn/guide/develop/openai/introduction) | [官方MD](https://docs.bigmodel.cn/cn/guide/develop/openai/introduction.md) | 200；text/markdown；10,867字节 |
| 对话补全 | [网页](https://docs.bigmodel.cn/api-reference/模型-api/对话补全) | [官方MD](https://docs.bigmodel.cn/api-reference/模型-api/对话补全.md) | 200；text/markdown；63,995字节 |

### Anthropic Messages

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| Claude API 兼容 | [网页](https://docs.bigmodel.cn/cn/guide/develop/claude/introduction) | [官方MD](https://docs.bigmodel.cn/cn/guide/develop/claude/introduction.md) | 200；text/markdown；5,646字节 |

### Responses API

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| Response API 兼容 | [网页](https://docs.bigmodel.cn/cn/guide/develop/responses/introduction) | [官方MD](https://docs.bigmodel.cn/cn/guide/develop/responses/introduction.md) | 200；text/markdown；11,855字节 |
| 创建 Response | [网页](https://docs.bigmodel.cn/api-reference/response/创建-response) | [官方MD](https://docs.bigmodel.cn/api-reference/response/创建-response.md) | 200；text/markdown；37,332字节 |
| 查询 Response | [网页](https://docs.bigmodel.cn/api-reference/response/查询-response) | [官方MD](https://docs.bigmodel.cn/api-reference/response/查询-response.md) | 200；text/markdown；13,965字节 |
| 查询输入项列表 | [网页](https://docs.bigmodel.cn/api-reference/response/查询输入项列表) | [官方MD](https://docs.bigmodel.cn/api-reference/response/查询输入项列表.md) | 200；text/markdown；9,968字节 |
| 删除 Response | [网页](https://docs.bigmodel.cn/api-reference/response/删除-response) | [官方MD](https://docs.bigmodel.cn/api-reference/response/删除-response.md) | 200；text/markdown；4,084字节 |

## 阿里云百炼

7/7官方MD均已直接下载成功，地址均由[百炼官方llms.txt](https://help.aliyun.com/zh/model-studio/llms.txt)逐条列出。这里是官方Markdown响应，不是本地HTML转写。

### Chat Completions

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| OpenAI兼容-Chat | [网页](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-chat-completions) | [官方MD](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-chat-completions.md) | 200；text/markdown；160,779字节 |

### Anthropic Messages

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| Anthropic兼容-Messages | [网页](https://help.aliyun.com/zh/model-studio/anthropic-api-messages) | [官方MD](https://help.aliyun.com/zh/model-studio/anthropic-api-messages.md) | 200；text/markdown；86,457字节 |

### Responses API

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| 创建响应 | [网页](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-responses) | [官方MD](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-responses.md) | 200；text/markdown；139,071字节 |
| 获取响应 | [网页](https://help.aliyun.com/zh/model-studio/retrieve-a-response) | [官方MD](https://help.aliyun.com/zh/model-studio/retrieve-a-response.md) | 200；text/markdown；18,733字节 |
| 删除响应 | [网页](https://help.aliyun.com/zh/model-studio/delete-a-response) | [官方MD](https://help.aliyun.com/zh/model-studio/delete-a-response.md) | 200；text/markdown；4,630字节 |
| 获取输入项列表 | [网页](https://help.aliyun.com/zh/model-studio/list-input-items) | [官方MD](https://help.aliyun.com/zh/model-studio/list-input-items.md) | 200；text/markdown；10,245字节 |
| OpenAI Responses接口兼容 | [网页](https://help.aliyun.com/zh/model-studio/compatibility-with-openai-responses-api) | [官方MD](https://help.aliyun.com/zh/model-studio/compatibility-with-openai-responses-api.md) | 200；text/markdown；61,870字节 |

## 百度千帆

本轮15个网页均HTTP 200，未确认独立官方MD下载地址；已找到两种官方原生数据来源：

- 12个API页（含4个别名）内嵌 `script#API_DOC_DATA`，含请求、响应、嵌套参数、说明和示例。采集时应解析这些数据，避免只转换网页可见文字而漏掉折叠字段。
- 3个指南页通过网页的preload链接提供 `page-data.json`，均HTTP 200、application/json。正文位于 `result.data.markdownRemark.html`，实际是HTML，不是原始Markdown。可只转换这一块正文，减少导航污染。

中国站与国际站Anthropic指南分别保留范围，不能互相覆盖。下列CDN JSON地址来自官方页面，属于站点实现细节；自动采集应从稳定网页入口重新发现，不假定路径永久不变。

### Chat Completions

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| 文本生成 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/wmwbl48n4) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析 |
| 视觉理解 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/ymwbl48ky) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析 |

### Anthropic Messages

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| anthropic-claude-api-compatibility（国际站） | [网页](https://intl.cloud.baidu.com/en/doc/qianfan/s/tmv7krpfw) | [正文JSON](https://bce.bdstatic.com/p3m/bce-doc-en/online/qianfan/en/doc/qianfan/s/page-data/tmv7krpfw/page-data.json)（内含HTML） | 200；application/json；33,632字节 |
| Anthropic Claude API 兼容（中国站） | [网页](https://cloud.baidu.com/doc/qianfan-docs/s/6mh3e6gjp) | [正文JSON](https://bce.bdstatic.com/p3m/bce-doc/online/qianfan-docs/doc/qianfan-docs/s/page-data/6mh3e6gjp/page-data.json)（内含HTML） | 200；application/json；32,307字节 |

### Responses API

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| 创建模型响应 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/dmwbl48vd) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析 |
| The Response Object | [网页](https://cloud.baidu.com/doc/qianfan-api/s/pmwbl48ta) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析 |
| 查询模型响应 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/tmwbl48q1) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析 |
| 获取响应上下文 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/emwbl4911) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析 |
| 删除模型响应 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/Ymwbl48ru) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析 |
| 流式响应 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析 |
| 创建模型响应 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/omwbqlrbd) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析；与 `create` 的参数JSON哈希相同，仅保留别名关系 |
| 创建模型响应 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/Pmwbk7e69) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析；与 `create` 的参数JSON哈希相同，仅保留别名关系 |
| The Response Object | [网页](https://cloud.baidu.com/doc/qianfan-api/s/6mwbqlfvg) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析；与 `response-object` 的参数JSON哈希相同，仅保留别名关系 |
| 流式响应 | [网页](https://cloud.baidu.com/doc/qianfan-api/s/smwbqlg4b) | 网页内 `API_DOC_DATA` | 200；参数JSON已解析；与 `streaming` 的参数JSON哈希相同，仅保留别名关系 |
| Responses API 使用指南 | [网页](https://cloud.baidu.com/doc/qianfan-docs/s/4mi400l1m) | [正文JSON](https://bce.bdstatic.com/p3m/bce-doc/online/qianfan-docs/doc/qianfan-docs/s/page-data/4mi400l1m/page-data.json)（内含HTML） | 200；application/json；77,070字节 |

四个旧候选现在有明确的重复证据：本轮API_DOC_DATA的SHA256分别与上表主入口一致。建议新基线只保存一份对应正文，别名URL保留在索引中；以后若内容分化再重新判定。旧快照作为历史记录保留。

## 天翼云星辰TokenHub

产品范围为星辰TokenHub。6条关联实际是3份协议参考＋1份共用错误说明；错误说明应保存一份，由三个协议引用。

本轮未确认独立官方Markdown下载入口。下表区分官网页面与正文数据入口；JSON中提供的正文资源仍须按实际格式识别，不因字段名或文件后缀称为Markdown。

### Chat Completions

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| OpenAI兼容-Chat | [网页](https://www.ctyun.cn/document/11061839/11099156) | [页面数据JSON](https://www.ctyun.cn/v2/portal/book/page/Get?pageId=11099156) → 正文资源 | 正文200；text/html；14,735字节 |
| 共用错误说明 | [网页](https://www.ctyun.cn/document/11061839/11099345) | [页面数据JSON](https://www.ctyun.cn/v2/portal/book/page/Get?pageId=11099345) → 正文资源 | 正文200；text/html；11,632字节；三个协议共用一页 |

### Anthropic Messages

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| Anthropic兼容-Messages | [网页](https://www.ctyun.cn/document/11061839/11099117) | [页面数据JSON](https://www.ctyun.cn/v2/portal/book/page/Get?pageId=11099117) → 正文资源 | 正文200；text/html；13,629字节 |
| 共用错误说明 | [网页](https://www.ctyun.cn/document/11061839/11099345) | [页面数据JSON](https://www.ctyun.cn/v2/portal/book/page/Get?pageId=11099345) → 正文资源 | 正文200；text/html；11,632字节；三个协议共用一页 |

### Responses API

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| OpenAI兼容-Responses | [网页](https://www.ctyun.cn/document/11061839/11101268) | [页面数据JSON](https://www.ctyun.cn/v2/portal/book/page/Get?pageId=11101268) → 正文资源 | 正文200；text/html；33,073字节 |
| 共用错误说明 | [网页](https://www.ctyun.cn/document/11061839/11099345) | [页面数据JSON](https://www.ctyun.cn/v2/portal/book/page/Get?pageId=11099345) → 正文资源 | 正文200；text/html；11,632字节；三个协议共用一页 |

官方页面前端调用上述 `Get?pageId=...` 接口，返回 `data.contentPath`。4份独立正文均返回HTTP 200、text/html;charset=UTF-8，已经验证有实际正文。正文资源地址应每轮动态读取，不固定保存可能变化的资源路径；后续按HTML转换，不能标为官方原生MD。

## 硅基流动

当前两页均可获取官方HTML，未确认可用的独立官方Markdown下载地址：新站对应.md返回404，旧站.md跳转为新站HTML，不能计为MD下载成功。

两页官方Next.js页面数据里有请求JSON Schema，已读到 `messages.items` 的嵌套字段及required等约束。它可用于补足可见HTML省略的请求字段；尚不代表响应、流式事件和所有分支已经完整提取。当前入口显示英文，需要保留语言标记。

本轮检查当前官方导航的20个API条目，未定位明确Responses接口参考；不据此断言平台不支持。

### Chat Completions

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| 创建对话请求（OpenAI） | [网页](https://api-docs.siliconflow.cn/docs/api/chat-completions-post) | 网页内请求JSON Schema | 200；官方HTML；请求schema已解析 |

### Anthropic Messages

| 文档 | 官网网页 | 官方MD / 原生来源 | 本轮实测与关系 |
|---|---|---|---|
| 创建对话请求（Anthropic） | [网页](https://api-docs.siliconflow.cn/docs/api/messages-post) | 网页内请求JSON Schema | 200；官方HTML；请求schema已解析 |

### Responses API

尚未定位明确官方接口文档；不等于不支持。

## 复核后接入采集器的方式

1. 有官方MD的页面优先直接保存MD，保留网页URL用于人工定位。
2. 智谱OpenAPI、百度参数JSON、硅基请求schema保留结构层级，再由确定性渲染生成可读文档。
3. 百度指南、天翼正文按实际HTML格式提取，避免导航和脚本混入正文。
4. 同一份共用文档或别名只保存一份正文，在协议目录索引中引用。
5. 每次校验状态码、内容类型和关键结构；下载失败保留上次成功版本并明确标为旧数据，不能误报文档删除或未变化。

DeepSeek已完成官方MD、公共目录及排除项适配；其他厂商的上述接入方式仍是后续方案。未将未经逐字段审核的页面标为comparison_ready。
