# 华为与智谱 · Responses API

文档对比日期为 2026-12-11。输入批次结束时间为 2026-12-11T04:02:57.163501+00:00。适用模型以各端官方页面为准。历史实测记录未随批次提供，用例状态均为待执行。

## 会影响接入的差异

| 字段或行为 | 华为 Responses API | 智谱 Responses API | 差异与待测点 |
|---|---|---|---|
| 创建与最低请求 | model、input 必填，支持字符串与数组；西南-贵阳一；接口不支持多模态输入（H123–146） | model、input 必填，/api/v1/responses（Z create 的 paths 与 CreateResponseRequest） | 先分别用有效模型、同一纯文本提示、相同非流式设置建立基线 |
| store、previous_response_id | store 固定 false（H147）；续接 ID 的请求规则未列 | store 默认 false，设 true 才可查询、删除和续接，续接 ID 有效期 7 天（Z create:191–197） | 不能共享有状态客户端；华为要求显式回传完整历史。华为 store=true 被拒还是忽略待测 |
| 查询、输入项、删除 | 华为来源只列创建；三类管理路径尚无证据 | 另有 GET /responses/{id}、GET /responses/{id}/input_items、DELETE /responses/{id}；input_items 默认倒序，limit 1–100 默认 20，after 用上一页 last_id；指南明确暂无 cancel（Z compatibility-guide:24,419–424；input-items:43–80） | 智谱用本次创建的临时记录测试分页、删除及删除后回读。不能由华为文档缺项推出 404 |
| temperature、top_p | [0,2]、[0,1]；GLM-5.3 的默认值分别为 1 和 0.95；不同模型另见 H172–181 | [0,1]、[0.01,1]，均限两位小数；GLM-5.3 默认 1 和 0.95（Z create:148–159） | 在双方均可调用 GLM-5.3 的条件下，仅改一项。分别用 temperature=1.01、top_p=0 测跨范围，用 0.555 测精度；保存错误或回显值 |
| max_output_tokens | 可传 null，GLM-5.3 属“其他模型”默认 4K，且计入思考；上限随模型（H168–171） | 1–131072，默认 65536，含回答与思考（Z create:160–165） | 省略、显式 null、输出截断分别验；根据实际 usage 区分回答与推理开销 |
| tool_choice 与工具 | GLM-5.4 仅 auto，GLM-5.3/5.2 为 none/auto/指定函数，华为 DeepSeek-V4.1-Flash-1017 为 none/auto/required（H375–389）；支持 function、namespace（H186–215） | create:173–185 列出的工具类型包括 function、namespace、custom、web_search；tool_choice 只列 none/auto | 泛化华为的 required 或 named 到全部模型会产生错判；先用 function 的 auto 跑通，再分别传 named、required |
| SSE 终止、用量与回显 | 表列终止 response.completed，usage 在此出现；首事件无 usage；同步与 SSE 的时间戳序列化不同；SSE tools 固定空数组、tool_choice=null、缺 store、instructions 省略请求时在 SSE 为 null（H285–304、366–374） | 终止事件名为 response.completed、response.failed、response.incomplete 或 error，不发 [DONE]（Z compatibility-guide:198–217） | 使用原始 SSE 保存事件名、sequence_number、usage 键是否存在、最终 payload。华为同步 status=incomplete 不能证明流式发送 response.incomplete |
| 错误 | H225–231 明确区分 max_output_tokens 与 content_filter；status 是响应内字段 | retrieve、delete、input-items 的 Error schema 列字符串 error.code（各文档末段） | 必须同时留 HTTP 状态、结构化错误码和响应内 status；输入非法和生成被截断是两种测试 |

创建端点为华为 `POST https://api.modelarts-maas.com/v1/responses`（H133），智谱 `POST https://open.bigmodel.cn/api/v1/responses`（Z compatibility-guide:149）。华为说明服务端无状态，多轮需在 input 中回传历史（H128）。智谱另列 input_image 与 input_file，华为明确限制多模态输入（H124）。查询输入项时检查 has_more、first_id 和 last_id；删除只使用本轮创建的记录。

## 实测交接

用原始 HTTP 在每个接口分别建立正控。最小请求为 `{"model":"<本端可用模型>","input":"只回复 OK","stream":false}`。使用双方可用的相同模型版本时记下部署，无法对齐时按各自模型报告。

| 用例 ID | 场景 | 操作与判据 |
|---|---|---|
| ZR-CREATE | 创建与最低请求 | 先分别用有效模型、同一纯文本提示、相同非流式设置建立基线 |
| ZR-STATE | store、previous_response_id | 不能共享有状态客户端；华为要求显式回传完整历史。华为 store=true 被拒还是忽略待测 |
| ZR-MANAGE | 查询、输入项、删除 | 智谱用本次创建的临时记录测试分页、删除及删除后回读。不能由华为文档缺项推出 404 |
| ZR-SAMPLING | temperature、top_p | 在双方均可调用 GLM-5.3 的条件下，仅改一项。分别用 temperature=1.01、top_p=0 测跨范围，用 0.555 测精度；保存错误或回显值 |
| ZR-TOKENS | max_output_tokens | 省略、显式 null、输出截断分别验；根据实际 usage 区分回答与推理开销 |
| ZR-TOOLS | tool_choice 与工具 | 泛化华为的 required 或 named 到全部模型会产生错判；先用 function 的 auto 跑通，再分别传 named、required |
| ZR-SSE | SSE 终止、用量与回显 | 使用原始 SSE 保存事件名、sequence_number、usage 键是否存在、最终 payload。华为同步 status=incomplete 不能证明流式发送 response.incomplete |
| ZR-ERROR | 错误 | 必须同时留 HTTP 状态、结构化错误码和响应内 status；输入非法和生成被截断是两种测试 |

每次记录用例 ID、来源批次、厂商、接口和区域、实际请求/响应模型、SDK 或原始 HTTP、思考与工具模式、时间、脱敏请求、响应或 SSE 原帧。区分拒绝、接受但效果未判定、可观察效果。关联历史记录时附原用例与原始证据位置；缺关键条件时标为待复现。

## 查询、输入项与删除操作

下表路径相对于智谱服务基址 `https://open.bigmodel.cn/api/v1`。本批华为参考仅登记创建操作。

| 字段或行为 | 华为 Responses API | 智谱 Responses API | 差异与待测点 |
|---|---|---|---|
| GET 查询响应 | 未登记查询入口 | GET /responses/{response_id}；路径 ID 必填 | 用 store=true 得到的 ID 查询，对照 store=false 再查询。 |
| GET 分页参数 | 未登记输入项入口 | GET /responses/{response_id}/input_items；按 order、after、limit 分页 | 用 limit=1 翻页，核对顺序和唯一 ID。 |
| GET 分页响应 | 未登记输入项入口 | object、data、first_id、last_id、has_more | 用已知输入数检查翻页重复与遗漏。 |
| DELETE 删除 | 未登记删除入口 | DELETE /responses/{response_id}；检查 id、object=response、deleted=true〔Z delete:73–91〕 | 记录删除及随后回读的 HTTP 状态与错误码。 |

离线回放：H704–736 的 8 个 `response.output_text.delta` 按同一 `item_id`、`content_index` 拼接，与 `output_text.done.text`、`output_item.done.item.content[0].text` 相同。此样本只覆盖正常文本输出。智谱 create 的 `ResponseStreamEvent` 联合列出 19 种事件，`error` 的 `code` 与 `message` 在事件顶层。ZR-STATE/ZR-TOOLS：以 `store=true` 创建首轮，用该响应的 `id` 作 `previous_response_id`；工具结果放在新 `input`，其 `call_id` 必须复制首轮函数调用项的 `call_id`。状态用例在首轮放入独立随机标记，第二轮只问该标记，固定提问和模型，对照仅传续接 ID、显式历史、无历史三种输入，记录是否逐字复现。ZR-MANAGE 以同一条已保存记录核对查询、分页、删除及删除后回读，保留各步 HTTP 状态和错误体。依据为 Z compatibility-guide:219–235、288–304、356，以及 create · InputFunctionCallOutput。

## 逐字段索引

同一字段在请求、同步响应、流式响应中分别列出。路径用点号连接，数组元素沿用字段名；联合类型以单元格里的 schema 名或华为原表行号定位分支。“必填”指所在对象分支。索引只列结构化定义，描述中的生效条件及文档冲突见前两节。“未在本节索引定位”需回查正文或指南。

### 请求

| 字段或行为 | 华为 Responses API | 智谱 Responses API | 差异与待测点 |
|---|---|---|---|
| `input` | string/object[] · 必填 〔L145〕 | string · 必填 〔CreateResponseRequest / 文本〕<br>array · 必填 〔CreateResponseRequest / 输入项列表〕<br>元素 · object 〔InputMessage, InputFunctionCall, InputFunctionCallOutput, InputReasoning〕 | 逐列核对类型、分支与约束 |
| `input.arguments` | string · 必填 〔L160〕 | string · 必填 〔InputFunctionCall〕 | 逐列核对类型、分支与约束 |
| `input.call_id` | string · 必填 〔L158, L162〕 | string · 必填 〔InputFunctionCall, InputFunctionCallOutput〕 | 逐列核对类型、分支与约束 |
| `input.content` | 消息项必填 string 或内容块数组；reasoning 项可省略，传入时为 reasoning_text 块数组 〔H154–156、164–167〕 | string · 必填 〔InputMessage / 文本〕<br>object · 仅 InputReasoning 分支直接引用 ReasoningTextPart 〔Z create:919–932、1201–1214〕<br>array · 必填 〔InputMessage / 内容块列表〕<br>元素 · object 〔InputContentPart / 文本输入, InputContentPart / 图像输入, InputContentPart / 文件输入, InputContentPart / 助手文本回放〕 | 逐列核对类型、分支与约束 |
| `input.content.file_data` | 未在本节索引定位 | string 〔InputContentPart / 文件输入〕 | 已有字段定义：智谱 Responses API |
| `input.content.file_url` | 未在本节索引定位 | string 〔InputContentPart / 文件输入〕 | 已有字段定义：智谱 Responses API |
| `input.content.image_url` | 未在本节索引定位 | string · 必填 〔InputContentPart / 图像输入〕 | 已有字段定义：智谱 Responses API |
| `input.content.text` | string · 必填 〔L156, L167〕 | string · 必填 〔InputContentPart / 文本输入, InputContentPart / 助手文本回放, ReasoningTextPart〕 | 逐列核对类型、分支与约束 |
| `input.content.type` | string · 消息内容块为 input_text；推理内容块为 reasoning_text 〔H155、166〕 | string · 枚举 ["input_text"] · 必填 〔InputContentPart / 文本输入〕<br>string · 枚举 ["input_image"] · 必填 〔InputContentPart / 图像输入〕<br>string · 枚举 ["input_file"] · 必填 〔InputContentPart / 文件输入〕<br>string · 枚举 ["output_text"] · 必填 〔InputContentPart / 助手文本回放〕<br>string · 枚举 ["reasoning_text"] · 必填 〔ReasoningTextPart〕 | 逐列核对类型、分支与约束 |
| `input.name` | string · 必填 〔L159〕 | string · 必填 〔InputFunctionCall〕 | 逐列核对类型、分支与约束 |
| `input.namespace` | 未在本节索引定位 | string 〔InputFunctionCall〕 | 已有字段定义：智谱 Responses API |
| `input.output` | string · 必填 〔L163〕 | string · 必填 〔InputFunctionCallOutput〕 | 逐列核对类型、分支与约束 |
| `input.role` | string · 必填 〔L148〕 | string · 枚举 ["user","system","assistant","developer"] · 必填 〔InputMessage〕 | 逐列核对类型、分支与约束 |
| `input.type` | string · 必填 〔L157, L161, L164〕 | string · 枚举 ["message"] · 必填 〔InputMessage〕<br>string · 枚举 ["function_call"] · 必填 〔InputFunctionCall〕<br>string · 枚举 ["function_call_output"] · 必填 〔InputFunctionCallOutput〕<br>string · 枚举 ["reasoning"] · 必填 〔InputReasoning〕 | 逐列核对类型、分支与约束 |
| `instructions` | string · 可选 〔L146〕 | string 〔CreateResponseRequest〕 | 逐列核对类型、分支与约束 |
| `max_output_tokens` | integer/null · 可选 〔L168〕 | integer · 默认 65536 · ≥ 1 · ≤ 131072 〔CreateResponseRequest〕 | 逐列核对类型、分支与约束 |
| `model` | string · 必填 〔L144〕 | string · 必填 〔CreateResponseRequest〕 | 逐列核对类型、分支与约束 |
| `previous_response_id` | 未在本节索引定位 | string 〔CreateResponseRequest〕 | 已有字段定义：智谱 Responses API |
| `prompt_cache_key` | 未在本节索引定位 | string 〔CreateResponseRequest〕 | 已有字段定义：智谱 Responses API |
| `reasoning` | 未在本节索引定位 | object 〔ReasoningConfig〕 | 已有字段定义：智谱 Responses API |
| `reasoning.effort` | 未在本节索引定位 | string · 枚举 ["none","minimal","low","medium","high","xhigh","max"] · 默认 max 〔ReasoningConfig〕 | 已有字段定义：智谱 Responses API |
| `stop` | 未在本节索引定位 | array 〔CreateResponseRequest〕<br>元素 · string 〔CreateResponseRequest〕 | 已有字段定义：智谱 Responses API |
| `store` | boolean · 可选 〔L147〕 | boolean · 默认 false 〔CreateResponseRequest〕 | 逐列核对类型、分支与约束 |
| `stream` | boolean/null · 可选 〔L182〕 | boolean · 默认 false 〔CreateResponseRequest〕 | 逐列核对类型、分支与约束 |
| `temperature` | float/null · 可选 · [0,2] 〔L172〕 | number · ≥ 0 · ≤ 1 〔CreateResponseRequest〕 | 逐列核对类型、分支与约束 |
| `text` | 未在本节索引定位 | object 〔TextConfig〕 | 已有字段定义：智谱 Responses API |
| `text.format` | 未在本节索引定位 | object 〔TextConfig〕 | 已有字段定义：智谱 Responses API |
| `text.format.type` | 未在本节索引定位 | string · 枚举 ["text","json_object"] 〔TextConfig〕 | 已有字段定义：智谱 Responses API |
| `tool_choice` | string/object · 可选 〔L210〕 | string · 枚举 ["none","auto"] 〔CreateResponseRequest〕 | 逐列核对类型、分支与约束 |
| `tool_choice.name` | string · 仅指定函数（named）时必填 〔H217〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `tool_choice.type` | string · 仅指定函数（named）时必填 〔H216〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `tools` | object[]/null · 可选 〔L186〕 | array 〔CreateResponseRequest〕<br>元素 · object 〔FunctionTool, NamespaceTool, CustomTool, WebSearchTool〕 | 逐列核对类型、分支与约束 |
| `tools.description` | string · 可选 〔L192〕 | string 〔FunctionTool, NamespaceTool, CustomTool〕 | 逐列核对类型、分支与约束 |
| `tools.name` | string · 必填 〔L191〕 | string · 必填 〔FunctionTool, NamespaceTool, CustomTool〕 | 逐列核对类型、分支与约束 |
| `tools.parameters` | object · 可选 〔L193〕 | object 〔FunctionTool〕 | 逐列核对类型、分支与约束 |
| `tools.tools` | namespace 工具内嵌的函数工具数组 〔H186〕 | array 〔NamespaceTool〕<br>元素 · object 〔FunctionTool〕 | 两端均有嵌套函数列表。 |
| `tools.tools.description` | 未在本节索引定位 | string 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `tools.tools.name` | 未在本节索引定位 | string · 必填 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `tools.tools.parameters` | 未在本节索引定位 | object 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `tools.tools.type` | 未在本节索引定位 | string · 枚举 ["function"] · 必填 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `tools.type` | string · 必填 〔L187〕 | string · 枚举 ["function"] · 必填 〔FunctionTool〕<br>string · 枚举 ["namespace"] · 必填 〔NamespaceTool〕<br>string · 枚举 ["custom"] · 必填 〔CustomTool〕<br>string · 枚举 ["web_search"] · 必填 〔WebSearchTool〕 | 逐列核对类型、分支与约束 |
| `top_p` | float/null · 可选 · [0,1] 〔L177〕 | number · ≥ 0.01 · ≤ 1 〔CreateResponseRequest〕 | 逐列核对类型、分支与约束 |

### 响应

| 字段或行为 | 华为 Responses API | 智谱 Responses API | 差异与待测点 |
|---|---|---|---|
| `background` | boolean 〔L263〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `completed_at` | integer 〔L224〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `created_at` | integer 〔L223〕 | integer 〔Response〕 | 逐列核对类型、分支与约束 |
| `error` | null 〔L262〕 | 可为 null 〔Response〕<br>object 〔ResponseError〕 | 逐列核对类型、分支与约束 |
| `error.code` | 未在本节索引定位 | string 〔ResponseError〕 | 已有字段定义：智谱 Responses API |
| `error.message` | 未在本节索引定位 | string 〔ResponseError〕 | 已有字段定义：智谱 Responses API |
| `id` | string 〔L221〕 | string 〔Response〕 | 逐列核对类型、分支与约束 |
| `incomplete_details` | object/null 〔L228〕 | 可为 null 〔Response〕<br>object 〔IncompleteDetails〕 | 逐列核对类型、分支与约束 |
| `incomplete_details.reason` | string 〔L229〕 | string 〔IncompleteDetails〕 | 逐列核对类型、分支与约束 |
| `instructions` | string/null 〔L233〕 | string 〔Response〕 | 逐列核对类型、分支与约束 |
| `max_output_tokens` | 未在本节索引定位 | integer 〔Response〕 | 已有字段定义：智谱 Responses API |
| `metadata` | object 〔L274〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `model` | string 〔L232〕 | string 〔Response〕 | 逐列核对类型、分支与约束 |
| `object` | string 〔L222〕 | string · 枚举 ["response"] 〔Response〕 | 逐列核对类型、分支与约束 |
| `output` | object[] 〔L234〕 | array 〔Response〕<br>元素 · object 〔OutputMessage, OutputReasoning, OutputFunctionCall, OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `output.action` | 未在本节索引定位 | object 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `output.action.queries` | 未在本节索引定位 | array 〔OutputWebSearchCall〕<br>元素 · string 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `output.action.source` | 未在本节索引定位 | array 〔OutputWebSearchCall〕<br>元素 · string 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `output.action.type` | 未在本节索引定位 | string · 枚举 ["search"] 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `output.arguments` | string 〔L253〕 | string 〔OutputFunctionCall〕 | 逐列核对类型、分支与约束 |
| `output.call_id` | string 〔L251〕 | string 〔OutputFunctionCall〕 | 逐列核对类型、分支与约束 |
| `output.content` | object[] 〔L245〕 | object 〔OutputTextPart, ReasoningTextPart〕<br>array 〔OutputMessage / 输出文本列表〕<br>元素 · object 〔OutputTextPart〕 | 逐列核对类型、分支与约束 |
| `output.content.annotations` | array 〔L250〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `output.content.text` | string 〔L249〕 | string 〔OutputTextPart〕<br>string · 必填 〔ReasoningTextPart〕 | 逐列核对类型、分支与约束 |
| `output.content.type` | string · message 项为 output_text，reasoning 项为 reasoning_text 〔H245–249〕 | string · 枚举 ["output_text"] 〔OutputTextPart〕<br>string · 枚举 ["reasoning_text"] · 必填 〔ReasoningTextPart〕 | 逐列核对类型、分支与约束 |
| `output.id` | string 〔L239〕 | string 〔OutputMessage, OutputReasoning, OutputFunctionCall, OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `output.name` | string 〔L252〕 | string 〔OutputFunctionCall〕 | 逐列核对类型、分支与约束 |
| `output.namespace` | 命名空间内的 function_call 项回显服务标识 〔H186〕 | string 〔OutputFunctionCall〕 | 读取 output[] 中的函数调用项。 |
| `output.result` | 未在本节索引定位 | array 〔OutputWebSearchCall〕<br>元素 · object 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `output.role` | string 〔L244〕 | string · 枚举 ["assistant"] 〔OutputMessage〕 | 逐列核对类型、分支与约束 |
| `output.status` | string 〔L240〕 | string 〔OutputMessage, OutputReasoning, OutputFunctionCall, OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `output.type` | string 〔L235〕 | string · 枚举 ["message"] 〔OutputMessage〕<br>string · 枚举 ["reasoning"] 〔OutputReasoning〕<br>string · 枚举 ["function_call"] 〔OutputFunctionCall〕<br>string · 枚举 ["web_search_call"] 〔OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `parallel_tool_calls` | boolean 〔L265〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `reasoning` | object 〔L279〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `status` | string 〔L225〕 | string · 枚举 ["completed","failed","in_progress","incomplete"] 〔Response〕 | 逐列核对类型、分支与约束 |
| `store` | boolean 〔L264〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `temperature` | float 〔L272〕 | number 〔Response〕 | 逐列核对类型、分支与约束 |
| `text` | object 〔L275〕 | object 〔TextConfig〕 | 逐列核对类型、分支与约束 |
| `text.format` | object 〔L276〕 | object 〔TextConfig〕 | 逐列核对类型、分支与约束 |
| `text.format.type` | string 〔L277〕 | string · 枚举 ["text","json_object"] 〔TextConfig〕 | 逐列核对类型、分支与约束 |
| `tool_choice` | string/object 〔L267〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `tools` | array 〔L266〕 | array 〔Response〕<br>元素 · object 〔FunctionTool, NamespaceTool, CustomTool, WebSearchTool〕 | 逐列核对类型、分支与约束 |
| `tools.description` | 未在本节索引定位 | string 〔FunctionTool, NamespaceTool, CustomTool〕 | 已有字段定义：智谱 Responses API |
| `tools.name` | 未在本节索引定位 | string · 必填 〔FunctionTool, NamespaceTool, CustomTool〕 | 已有字段定义：智谱 Responses API |
| `tools.parameters` | 未在本节索引定位 | object 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `tools.tools` | 未在本节索引定位 | array 〔NamespaceTool〕<br>元素 · object 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `tools.tools.description` | 未在本节索引定位 | string 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `tools.tools.name` | 未在本节索引定位 | string · 必填 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `tools.tools.parameters` | 未在本节索引定位 | object 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `tools.tools.type` | 未在本节索引定位 | string · 枚举 ["function"] · 必填 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `tools.type` | 未在本节索引定位 | string · 枚举 ["function"] · 必填 〔FunctionTool〕<br>string · 枚举 ["namespace"] · 必填 〔NamespaceTool〕<br>string · 枚举 ["custom"] · 必填 〔CustomTool〕<br>string · 枚举 ["web_search"] · 必填 〔WebSearchTool〕 | 已有字段定义：智谱 Responses API |
| `top_p` | float 〔L273〕 | number 〔Response〕 | 逐列核对类型、分支与约束 |
| `truncation` | string 〔L278〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `usage` | object 〔L254〕 | object 〔Usage〕 | 逐列核对类型、分支与约束 |
| `usage.input_tokens` | integer 〔L255〕 | integer 〔Usage〕 | 逐列核对类型、分支与约束 |
| `usage.input_tokens_details` | object 〔L258〕 | object 〔Usage〕 | 逐列核对类型、分支与约束 |
| `usage.input_tokens_details.cached_tokens` | integer 〔L259〕 | integer 〔Usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens` | integer 〔L256〕 | integer 〔Usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens_details` | object 〔L260〕 | object 〔Usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens_details.reasoning_tokens` | integer 〔L261〕 | integer 〔Usage〕 | 逐列核对类型、分支与约束 |
| `usage.total_tokens` | integer 〔L257〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |

### 流式

| 字段或行为 | 华为 Responses API | 智谱 Responses API | 差异与待测点 |
|---|---|---|---|
| `arguments` | string 〔L363〕 | string 〔EventFunctionCallArgumentsDone〕 | 逐列核对类型、分支与约束 |
| `code` | 未在本节索引定位 | string 〔EventError〕 | 已有字段定义：智谱 Responses API |
| `content_index` | integer 〔L358〕 | integer 〔EventContentPartAdded, EventContentPartDone, EventOutputTextDelta, EventOutputTextDone〕 | 逐列核对类型、分支与约束 |
| `delta` | string 〔L360〕 | string 〔EventOutputTextDelta, EventFunctionCallArgumentsDelta, EventReasoningTextDelta〕 | 逐列核对类型、分支与约束 |
| `error` | 未在本节索引定位 | 事件 〔EventError〕 | 已有字段定义：智谱 Responses API |
| `item` | object 〔L337〕 | object 〔OutputMessage, OutputReasoning, OutputFunctionCall, OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `item.action` | 未在本节索引定位 | object 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `item.action.queries` | 未在本节索引定位 | array 〔OutputWebSearchCall〕<br>元素 · string 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `item.action.source` | 未在本节索引定位 | array 〔OutputWebSearchCall〕<br>元素 · string 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `item.action.type` | 未在本节索引定位 | string · 枚举 ["search"] 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `item.arguments` | 未在本节索引定位 | string 〔OutputFunctionCall〕 | 已有字段定义：智谱 Responses API |
| `item.call_id` | 未在本节索引定位 | string 〔OutputFunctionCall〕 | 已有字段定义：智谱 Responses API |
| `item.content` | 表列 object/null；message 项的 done 示例为内容块数组 〔H349、736〕 | object 〔OutputTextPart, ReasoningTextPart〕<br>array 〔OutputMessage / 输出文本列表〕<br>元素 · object 〔OutputTextPart〕 | 逐列核对类型、分支与约束 |
| `item.content.annotations` | 表列 object/null，正文及示例为空数组 〔H354、736〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `item.content.logprobs` | 表列 string，message 项示例为数组 [] 〔H355、736〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `item.content.text` | string 〔L353〕 | string 〔OutputTextPart〕<br>string · 必填 〔ReasoningTextPart〕 | 逐列核对类型、分支与约束 |
| `item.content.type` | string 〔L350〕 | string · 枚举 ["output_text"] 〔OutputTextPart〕<br>string · 枚举 ["reasoning_text"] · 必填 〔ReasoningTextPart〕 | 逐列核对类型、分支与约束 |
| `item.id` | string 〔L338〕 | string 〔OutputMessage, OutputReasoning, OutputFunctionCall, OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `item.name` | 未在本节索引定位 | string 〔OutputFunctionCall〕 | 已有字段定义：智谱 Responses API |
| `item.namespace` | 未在本节索引定位 | string 〔OutputFunctionCall〕 | 已有字段定义：智谱 Responses API |
| `item.result` | 未在本节索引定位 | array 〔OutputWebSearchCall〕<br>元素 · object 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `item.role` | string 〔L348〕 | string · 枚举 ["assistant"] 〔OutputMessage〕 | 逐列核对类型、分支与约束 |
| `item.status` | string 〔L343〕 | string 〔OutputMessage, OutputReasoning, OutputFunctionCall, OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `item.type` | string 〔L339〕 | string · 枚举 ["message"] 〔OutputMessage〕<br>string · 枚举 ["reasoning"] 〔OutputReasoning〕<br>string · 枚举 ["function_call"] 〔OutputFunctionCall〕<br>string · 枚举 ["web_search_call"] 〔OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `item_id` | string 〔L357〕 | string 〔EventContentPartAdded, EventContentPartDone, EventOutputTextDelta, EventOutputTextDone, EventFunctionCallArgumentsDelta, EventFunctionCallArgumentsDone, EventReasoningTextDelta, EventReasoningTextDone, EventWebSearchInProgress, EventWebSearchSearching, EventWebSearchCompleted〕 | 逐列核对类型、分支与约束 |
| `logprobs` | array 〔L364〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `message` | 未在本节索引定位 | string 〔EventError〕 | 已有字段定义：智谱 Responses API |
| `name` | string 〔L362〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `output_index` | integer 〔L356〕 | integer 〔EventOutputItemAdded, EventOutputItemDone, EventContentPartAdded, EventContentPartDone, EventOutputTextDelta, EventOutputTextDone, EventFunctionCallArgumentsDelta, EventFunctionCallArgumentsDone, EventReasoningTextDelta, EventReasoningTextDone, EventWebSearchInProgress, EventWebSearchSearching, EventWebSearchCompleted〕 | 逐列核对类型、分支与约束 |
| `part` | object 〔L359〕 | object 〔StreamContentPart〕 | 逐列核对类型、分支与约束 |
| `part.text` | 未在本节索引定位 | string 〔StreamContentPart〕 | 已有字段定义：智谱 Responses API |
| `part.type` | 未在本节索引定位 | string · 枚举 ["output_text","reasoning_text"] 〔StreamContentPart〕 | 已有字段定义：智谱 Responses API |
| `response` | object 〔L304〕 | object 〔Response〕 | 逐列核对类型、分支与约束 |
| `response.completed` | 事件 〔L299〕 | 事件 〔EventResponseCompleted〕 | 逐列核对类型、分支与约束 |
| `response.completed_at` | integer 〔L308〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `response.content_part.added` | 事件 〔L292〕 | 事件 〔EventContentPartAdded〕 | 逐列核对类型、分支与约束 |
| `response.content_part.done` | 事件 〔L297〕 | 事件 〔EventContentPartDone〕 | 逐列核对类型、分支与约束 |
| `response.created` | 事件 〔L287〕 | 事件 〔EventResponseCreated〕 | 逐列核对类型、分支与约束 |
| `response.created_at` | integer 〔L307〕 | integer 〔Response〕 | 逐列核对类型、分支与约束 |
| `response.error` | null 〔L331〕 | 可为 null 〔Response〕<br>object 〔ResponseError〕 | 逐列核对类型、分支与约束 |
| `response.error.code` | 未在本节索引定位 | string 〔ResponseError〕 | 已有字段定义：智谱 Responses API |
| `response.error.message` | 未在本节索引定位 | string 〔ResponseError〕 | 已有字段定义：智谱 Responses API |
| `response.failed` | 未在本节索引定位 | 事件 〔EventResponseFailed〕 | 已有字段定义：智谱 Responses API |
| `response.function_call_arguments.delta` | 事件 〔L294〕 | 事件 〔EventFunctionCallArgumentsDelta〕 | 逐列核对类型、分支与约束 |
| `response.function_call_arguments.done` | 事件 〔L295〕 | 事件 〔EventFunctionCallArgumentsDone〕 | 逐列核对类型、分支与约束 |
| `response.id` | string 〔L305〕 | string 〔Response〕 | 逐列核对类型、分支与约束 |
| `response.in_progress` | 事件 〔L288〕 | 事件 〔EventResponseInProgress〕 | 逐列核对类型、分支与约束 |
| `response.incomplete` | 未在本节索引定位 | 事件 〔EventResponseIncomplete〕 | 已有字段定义：智谱 Responses API |
| `response.incomplete_details` | object/null 〔L332〕 | 可为 null 〔Response〕<br>object 〔IncompleteDetails〕 | 逐列核对类型、分支与约束 |
| `response.incomplete_details.reason` | 未在本节索引定位 | string 〔IncompleteDetails〕 | 已有字段定义：智谱 Responses API |
| `response.instructions` | string 〔L314〕 | string 〔Response〕 | 逐列核对类型、分支与约束 |
| `response.max_output_tokens` | 未在本节索引定位 | integer 〔Response〕 | 已有字段定义：智谱 Responses API |
| `response.model` | string 〔L313〕 | string 〔Response〕 | 逐列核对类型、分支与约束 |
| `response.object` | string 〔L306〕 | string · 枚举 ["response"] 〔Response〕 | 逐列核对类型、分支与约束 |
| `response.output` | object[] 〔L315〕 | array 〔Response〕<br>元素 · object 〔OutputMessage, OutputReasoning, OutputFunctionCall, OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `response.output.action` | 未在本节索引定位 | object 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `response.output.action.queries` | 未在本节索引定位 | array 〔OutputWebSearchCall〕<br>元素 · string 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `response.output.action.source` | 未在本节索引定位 | array 〔OutputWebSearchCall〕<br>元素 · string 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `response.output.action.type` | 未在本节索引定位 | string · 枚举 ["search"] 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `response.output.arguments` | 未在本节索引定位 | string 〔OutputFunctionCall〕 | 已有字段定义：智谱 Responses API |
| `response.output.call_id` | 未在本节索引定位 | string 〔OutputFunctionCall〕 | 已有字段定义：智谱 Responses API |
| `response.output.content` | object[] 〔L325〕 | object 〔OutputTextPart, ReasoningTextPart〕<br>array 〔OutputMessage / 输出文本列表〕<br>元素 · object 〔OutputTextPart〕 | 逐列核对类型、分支与约束 |
| `response.output.content.annotations` | object[] 〔L330〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `response.output.content.text` | string 〔L329〕 | string 〔OutputTextPart〕<br>string · 必填 〔ReasoningTextPart〕 | 逐列核对类型、分支与约束 |
| `response.output.content.type` | string 〔L326〕 | string · 枚举 ["output_text"] 〔OutputTextPart〕<br>string · 枚举 ["reasoning_text"] · 必填 〔ReasoningTextPart〕 | 逐列核对类型、分支与约束 |
| `response.output.id` | string 〔L320〕 | string 〔OutputMessage, OutputReasoning, OutputFunctionCall, OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `response.output.name` | 未在本节索引定位 | string 〔OutputFunctionCall〕 | 已有字段定义：智谱 Responses API |
| `response.output.namespace` | 未在本节索引定位 | string 〔OutputFunctionCall〕 | 已有字段定义：智谱 Responses API |
| `response.output.result` | 未在本节索引定位 | array 〔OutputWebSearchCall〕<br>元素 · object 〔OutputWebSearchCall〕 | 已有字段定义：智谱 Responses API |
| `response.output.role` | string 〔L324〕 | string · 枚举 ["assistant"] 〔OutputMessage〕 | 逐列核对类型、分支与约束 |
| `response.output.status` | string 〔L321〕 | string 〔OutputMessage, OutputReasoning, OutputFunctionCall, OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `response.output.type` | string 〔L316〕 | string · 枚举 ["message"] 〔OutputMessage〕<br>string · 枚举 ["reasoning"] 〔OutputReasoning〕<br>string · 枚举 ["function_call"] 〔OutputFunctionCall〕<br>string · 枚举 ["web_search_call"] 〔OutputWebSearchCall〕 | 逐列核对类型、分支与约束 |
| `response.output_item.added` | 事件 〔L289〕 | 事件 〔EventOutputItemAdded〕 | 逐列核对类型、分支与约束 |
| `response.output_item.done` | 事件 〔L298〕 | 事件 〔EventOutputItemDone〕 | 逐列核对类型、分支与约束 |
| `response.output_text.delta` | 事件 〔L293〕 | 事件 〔EventOutputTextDelta〕 | 逐列核对类型、分支与约束 |
| `response.output_text.done` | 事件 〔L296〕 | 事件 〔EventOutputTextDone〕 | 逐列核对类型、分支与约束 |
| `response.reasoning_text.delta` | 事件 〔L290〕 | 事件 〔EventReasoningTextDelta〕 | 逐列核对类型、分支与约束 |
| `response.reasoning_text.done` | 事件 〔L291〕 | 事件 〔EventReasoningTextDone〕 | 逐列核对类型、分支与约束 |
| `response.status` | string 〔L309〕 | string · 枚举 ["completed","failed","in_progress","incomplete"] 〔Response〕 | 逐列核对类型、分支与约束 |
| `response.temperature` | float 〔L335〕 | number 〔Response〕 | 逐列核对类型、分支与约束 |
| `response.text` | 未在本节索引定位 | object 〔TextConfig〕 | 已有字段定义：智谱 Responses API |
| `response.text.format` | 未在本节索引定位 | object 〔TextConfig〕 | 已有字段定义：智谱 Responses API |
| `response.text.format.type` | 未在本节索引定位 | string · 枚举 ["text","json_object"] 〔TextConfig〕 | 已有字段定义：智谱 Responses API |
| `response.tool_choice` | string/object 〔L334〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `response.tools` | array 〔L333〕 | array 〔Response〕<br>元素 · object 〔FunctionTool, NamespaceTool, CustomTool, WebSearchTool〕 | 逐列核对类型、分支与约束 |
| `response.tools.description` | 未在本节索引定位 | string 〔FunctionTool, NamespaceTool, CustomTool〕 | 已有字段定义：智谱 Responses API |
| `response.tools.name` | 未在本节索引定位 | string · 必填 〔FunctionTool, NamespaceTool, CustomTool〕 | 已有字段定义：智谱 Responses API |
| `response.tools.parameters` | 未在本节索引定位 | object 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `response.tools.tools` | 未在本节索引定位 | array 〔NamespaceTool〕<br>元素 · object 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `response.tools.tools.description` | 未在本节索引定位 | string 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `response.tools.tools.name` | 未在本节索引定位 | string · 必填 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `response.tools.tools.parameters` | 未在本节索引定位 | object 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `response.tools.tools.type` | 未在本节索引定位 | string · 枚举 ["function"] · 必填 〔FunctionTool〕 | 已有字段定义：智谱 Responses API |
| `response.tools.type` | 未在本节索引定位 | string · 枚举 ["function"] · 必填 〔FunctionTool〕<br>string · 枚举 ["namespace"] · 必填 〔NamespaceTool〕<br>string · 枚举 ["custom"] · 必填 〔CustomTool〕<br>string · 枚举 ["web_search"] · 必填 〔WebSearchTool〕 | 已有字段定义：智谱 Responses API |
| `response.top_p` | float 〔L336〕 | number 〔Response〕 | 逐列核对类型、分支与约束 |
| `response.usage` | object，仅 response.completed 携带；首帧省略 〔H374、739–742〕 | object 〔Usage〕 | 按事件读取最终用量。 |
| `response.usage.input_tokens` | integer，见完成帧示例 〔H374、739–742〕 | integer 〔Usage〕 | 按事件读取最终用量。 |
| `response.usage.input_tokens_details` | object，见完成帧示例 〔H374、739–742〕 | object 〔Usage〕 | 按事件读取最终用量。 |
| `response.usage.input_tokens_details.cached_tokens` | integer，见完成帧示例 〔H374、739–742〕 | integer 〔Usage〕 | 按事件读取最终用量。 |
| `response.usage.output_tokens` | integer，见完成帧示例 〔H374、739–742〕 | integer 〔Usage〕 | 按事件读取最终用量。 |
| `response.usage.output_tokens_details` | object，见完成帧示例 〔H374、739–742〕 | object 〔Usage〕 | 按事件读取最终用量。 |
| `response.usage.output_tokens_details.reasoning_tokens` | integer，见完成帧示例 〔H374、739–742〕 | integer 〔Usage〕 | 按事件读取最终用量。 |
| `response.web_search_call.completed` | 未在本节索引定位 | 事件 〔EventWebSearchCompleted〕 | 已有字段定义：智谱 Responses API |
| `response.web_search_call.in_progress` | 未在本节索引定位 | 事件 〔EventWebSearchInProgress〕 | 已有字段定义：智谱 Responses API |
| `response.web_search_call.searching` | 未在本节索引定位 | 事件 〔EventWebSearchSearching〕 | 已有字段定义：智谱 Responses API |
| `sequence_number` | integer 〔L303〕 | integer 〔EventResponseCreated, EventResponseInProgress, EventResponseCompleted, EventResponseFailed, EventResponseIncomplete, EventOutputItemAdded, EventOutputItemDone, EventContentPartAdded, EventContentPartDone, EventOutputTextDelta, EventOutputTextDone, EventFunctionCallArgumentsDelta, EventFunctionCallArgumentsDone, EventReasoningTextDelta, EventReasoningTextDone, EventWebSearchInProgress, EventWebSearchSearching, EventWebSearchCompleted, EventError〕 | 逐列核对类型、分支与约束 |
| `text` | string 〔L361〕 | string 〔EventOutputTextDone, EventReasoningTextDone〕 | 逐列核对类型、分支与约束 |
| `type` | string 〔L302〕 | string · 枚举 ["response.created"] 〔EventResponseCreated〕<br>string · 枚举 ["response.in_progress"] 〔EventResponseInProgress〕<br>string · 枚举 ["response.completed"] 〔EventResponseCompleted〕<br>string · 枚举 ["response.failed"] 〔EventResponseFailed〕<br>string · 枚举 ["response.incomplete"] 〔EventResponseIncomplete〕<br>string · 枚举 ["response.output_item.added"] 〔EventOutputItemAdded〕<br>string · 枚举 ["response.output_item.done"] 〔EventOutputItemDone〕<br>string · 枚举 ["response.content_part.added"] 〔EventContentPartAdded〕<br>string · 枚举 ["response.content_part.done"] 〔EventContentPartDone〕<br>string · 枚举 ["response.output_text.delta"] 〔EventOutputTextDelta〕<br>string · 枚举 ["response.output_text.done"] 〔EventOutputTextDone〕<br>string · 枚举 ["response.function_call_arguments.delta"] 〔EventFunctionCallArgumentsDelta〕<br>string · 枚举 ["response.function_call_arguments.done"] 〔EventFunctionCallArgumentsDone〕<br>string · 枚举 ["response.reasoning_text.delta"] 〔EventReasoningTextDelta〕<br>string · 枚举 ["response.reasoning_text.done"] 〔EventReasoningTextDone〕<br>string · 枚举 ["response.web_search_call.in_progress"] 〔EventWebSearchInProgress〕<br>string · 枚举 ["response.web_search_call.searching"] 〔EventWebSearchSearching〕<br>string · 枚举 ["response.web_search_call.completed"] 〔EventWebSearchCompleted〕<br>string · 枚举 ["error"] 〔EventError〕 | 逐列核对类型、分支与约束 |

## 证据来源

华为 H0、H1、H2、H3 对应下列官方 HTML。原登记 Markdown 本次返回 HTTP 403；HTML 证据为单独核对。L 为本次网页阅读行号，网页改版时可按章节与字段名定位。智谱 Z 与 DeepSeek D/G 的行号和 schema 名对应下列批次正文。

- H3 [华为 Responses API 官方字段表](https://support.huaweicloud.com/model-call-maas/model-call-036.html)

- [zhipu.responses.compatibility-guide](https://docs.bigmodel.cn/cn/guide/develop/responses/introduction.md) · `zhipu/responses/compatibility-guide.md` · SHA-256 `51d4d56bfcdfd2c72fdb33ae901f7e88ad439650d28c4361ef0e63fa57eb9c0b`

- [zhipu.responses.create](https://docs.bigmodel.cn/api-reference/response/%E5%88%9B%E5%BB%BA-response.md) · `zhipu/responses/create.md` · SHA-256 `d1a74569fda56f2bfb0b10822edf7cc7d054da6b6d5cd4ffad8bf78f03d9b3c4`

- [zhipu.responses.retrieve](https://docs.bigmodel.cn/api-reference/response/%E6%9F%A5%E8%AF%A2-response.md) · `zhipu/responses/retrieve.md` · SHA-256 `f7d4c8c1e90d6d7ed0a06ff2b30d77243c4a50f9a9fdda821db21f28496adc9f`

- [zhipu.responses.input-items](https://docs.bigmodel.cn/api-reference/response/%E6%9F%A5%E8%AF%A2%E8%BE%93%E5%85%A5%E9%A1%B9%E5%88%97%E8%A1%A8.md) · `zhipu/responses/input-items.md` · SHA-256 `648f20bb9a2b72781ce7da3a87c0d209ce0cbbbbbc31f21b1f996a232f839b65`

- [zhipu.responses.delete](https://docs.bigmodel.cn/api-reference/response/%E5%88%A0%E9%99%A4-response.md) · `zhipu/responses/delete.md` · SHA-256 `8224f07bc1c0b1e3c12bd6fe8e3a5c16874862070d5e6514076b4f584f4cc93f`
