# 华为与DeepSeek · Responses API

文档对比日期为 2026-12-11。输入批次结束时间为 2026-12-11T04:02:57.163501+00:00。适用模型以各端官方页面为准。历史实测记录未随批次提供，用例状态均为待执行。

## 会影响接入的差异

| 字段或行为 | 华为 Responses API | DeepSeek Responses API | 差异与待测点 |
|---|---|---|---|
| input / instructions | input 必填，instructions 可选（H144–146） | 除 model 外 input、instructions 至少传一个（D compatibility:124–126） | 仅给 instructions、给空串、完全省略分别记录，不混为同一等价类 |
| 输入模态与角色 | 明确不支持多模态；消息列四种角色（H123–124、148–156） | deepseek-flash 处理 input_image；image_url 与 file_id 必须恰传一个，两者均缺或同时传按指南返回 400；assistant 图片也返回 400；developer 在 flash 映射为 system，在 v4-pro 映射为 user；file_id、file_url 支持性不同（D compatibility:104–111、162） | 同一小图片换角色，与纯文本基线对照；须记录模型及具体 content type |
| store、previous_response_id、conversation | 明确 store 固定 false，未列 previous_response_id、conversation（H147） | 无状态；指南标注上述能力不支持；兼容层常静默忽略，响应 store:false，previous_response_id:null（D compatibility:138–154、185–188） | 在首轮引入随机标记，第二轮固定 model 和新的 input（问首轮标记），分别测试无历史、仅追加 previous_response_id、显式回传完整历史，勿以 200 判断续接生效 |
| temperature、top_p | temperature [0,2]，top_p [0,1]，默认值依模型；华为 Flash 非思考 top_p=1（H172–181） | temperature 思考模式不生效；flash 在思考时 top_p 低于 0.95 按 0.95，非思考固定 1；v4-pro 思考时按是否启用工具固定为 0.95 或 1，非思考才使用传入值（D api:340–377；compatibility:127–128） | 不同模型 ID 分层测试；保留工具开关，读回显与分布，分别记录“可传”“回显”“行为”，不能将单次生成差异当阈值 |
| tool_choice、工具形态 | 华为 supported model 表依模型限制 required、named；列 function、namespace（H186–215、375–389） | 指南列 none/auto/required/named；custom 限定 apply_patch、其他名为 400；web_search 只 v4-pro 可执行，flash 忽略；tool_search 只 flash 客户端执行（D compatibility:131–132、172–181） | 首选无副作用函数，检查 function_call.name、call_id 以及把 function_call_output 回传后的最终文本。模型是否调用须与接口受理分开 |
| 输出与 SSE | 同步 status 列 completed/incomplete；流式终止表列 completed；初始无 usage，最后携带；同步日期整数秒、SSE 可为浮点秒（H223–231、285–304、366–374） | 流结束于 completed/incomplete/failed；首事件 usage:null；服务端网页工具执行成功时，从末事件 response.usage.server_tool_use 读取汇总计数（D compatibility:30–62、196–208） | 保存 omitted 与 null 的区别，检查短 token 上限触发的分支，以及增量重组是否与 output_text.done 一致 |
| parallel_tool_calls、text.verbosity、reasoning.summary | 本批华为请求字段表未明确列对应开关 | parallel_tool_calls 忽略且并行恒开；verbosity 可传无效；summary 可传但不生成摘要（D compatibility:133–137、185–188） | 用两个独立工具的确定性任务、参数省略/显式 false 的配对请求，收集多次结果。没有调用两次不能推出禁用了并行 |

创建端点为华为 `POST https://api.modelarts-maas.com/v1/responses`（H133），DeepSeek `POST https://api.deepseek.com/responses`（D api:202）。华为说明服务端无状态，多轮需在 input 中回传历史（H128）。DeepSeek 指南注明流结束时无 [DONE]。华为列有终止事件，本批证据不足以断言所有模型是否另外发哨兵。

## 实测交接

用原始 HTTP 在每个接口分别建立正控。最小请求为 `{"model":"<本端可用模型>","input":"只回复 OK","stream":false}`。使用双方可用的相同模型版本时记下部署，无法对齐时按各自模型报告。

| 用例 ID | 场景 | 操作与判据 |
|---|---|---|
| DR-INPUT | input / instructions | 仅给 instructions、给空串、完全省略分别记录，不混为同一等价类 |
| DR-MODALITY | 输入模态与角色 | 同一小图片换角色，与纯文本基线对照；须记录模型及具体 content type |
| DR-STATE | store、previous_response_id、conversation | 在首轮引入随机标记，第二轮固定 model 和新的 input（问首轮标记），分别测试无历史、仅追加 previous_response_id、显式回传完整历史，勿以 200 判断续接生效 |
| DR-SAMPLING | temperature、top_p | 不同模型 ID 分层测试；保留工具开关，读回显与分布，分别记录“可传”“回显”“行为”，不能将单次生成差异当阈值 |
| DR-TOOLS | tool_choice、工具形态 | 首选无副作用函数，检查 function_call.name、call_id 以及把 function_call_output 回传后的最终文本。模型是否调用须与接口受理分开 |
| DR-SSE | 输出与 SSE | 保存 omitted 与 null 的区别，检查短 token 上限触发的分支，以及增量重组是否与 output_text.done 一致 |
| DR-PARALLEL | parallel_tool_calls、text.verbosity、reasoning.summary | 用两个独立工具的确定性任务、参数省略/显式 false 的配对请求，收集多次结果。没有调用两次不能推出禁用了并行 |

每次记录用例 ID、来源批次、厂商、接口和区域、实际请求/响应模型、SDK 或原始 HTTP、思考与工具模式、时间、脱敏请求、响应或 SSE 原帧。区分拒绝、接受但效果未判定、可观察效果。关联历史记录时附原用例与原始证据位置；缺关键条件时标为待复现。

离线回放：H704–736 的 8 个 `response.output_text.delta` 按同一 `item_id`、`content_index` 拼接，与 `output_text.done.text`、`output_item.done.item.content[0].text` 相同。此样本只覆盖正常文本输出。D api:141–193 的文本样本含序号 0–17，10 个文本增量重组后与 done 相同。DR-TOOLS 的第二次请求显式重放首轮输入与返回的调用项，再追加 `type=function_call_output`、相同 `call_id` 和本地工具结果；若有推理项，按本端支持的明文格式一并回传。只变更结果 ID 做负控，保留错误体或实际答案（H157–167、921–929；D compatibility:88–96、162–165）。

## 逐字段索引

同一字段在请求、同步响应、流式响应中分别列出。路径用点号连接，数组元素沿用字段名；联合类型以单元格里的 schema 名或华为原表行号定位分支。“必填”指所在对象分支。索引只列结构化定义，描述中的生效条件及文档冲突见前两节。“未在本节索引定位”需回查正文或指南。

### 请求

| 字段或行为 | 华为 Responses API | DeepSeek Responses API | 差异与待测点 |
|---|---|---|---|
| `background` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `context_management` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `conversation` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `include` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `input` | string/object[] · 必填 〔L145〕 | 元素 · object 〔response-input-item〕<br>可选 · nullable=true 〔create-response-request〕<br>string 〔create-response-request / oneOf 1〕<br>array 〔create-response-request / oneOf 2〕 | 逐列核对类型、分支与约束 |
| `input.arguments` | string · 必填 〔L160〕 | 可选 〔response-input-item〕<br>string 〔response-input-item / oneOf 1〕<br>object 〔response-input-item / oneOf 2〕 | 逐列核对类型、分支与约束 |
| `input.call_id` | string · 必填 〔L158, L162〕 | 可选 · string 〔response-input-item〕 | 逐列核对类型、分支与约束 |
| `input.content` | 消息项必填 string 或内容块数组；reasoning 项可省略，传入时为 reasoning_text 块数组 〔H154–156、164–167〕 | 元素 · object 〔response-input-text-content-part, response-input-image-content-part, response-input-file-content-part, response-input-reasoning-text-content-part〕<br>可选 〔response-input-item〕<br>string 〔response-input-item / oneOf 1〕<br>array 〔response-input-item / oneOf 2〕 | 逐列核对类型、分支与约束 |
| `input.content.detail` | 未在本节索引定位 | 可选 · string · 枚举 ["low","high","original","auto"] 〔response-input-image-content-part〕 | 已有字段定义：DeepSeek Responses API |
| `input.content.file_id` | 未在本节索引定位 | 可选 · string 〔response-input-image-content-part〕<br>必填 · string 〔response-input-file-content-part〕 | 已有字段定义：DeepSeek Responses API |
| `input.content.image_url` | 未在本节索引定位 | 可选 · string 〔response-input-image-content-part〕 | 已有字段定义：DeepSeek Responses API |
| `input.content.text` | string · 必填 〔L156, L167〕 | 必填 · string 〔response-input-text-content-part, response-input-reasoning-text-content-part〕 | 逐列核对类型、分支与约束 |
| `input.content.type` | string · 消息内容块为 input_text；推理内容块为 reasoning_text 〔H155、166〕 | 必填 · string · 枚举 ["input_text","output_text"] 〔response-input-text-content-part〕<br>必填 · string · 枚举 ["input_image"] 〔response-input-image-content-part〕<br>必填 · string · 枚举 ["input_file"] 〔response-input-file-content-part〕<br>必填 · string · 枚举 ["reasoning_text"] 〔response-input-reasoning-text-content-part〕 | 逐列核对类型、分支与约束 |
| `input.execution` | 未在本节索引定位 | 可选 · string · 枚举 ["client"] 〔response-input-item〕 | 已有字段定义：DeepSeek Responses API |
| `input.name` | string · 必填 〔L159〕 | 可选 · string 〔response-input-item〕 | 逐列核对类型、分支与约束 |
| `input.output` | string · 必填 〔L163〕 | 元素 · object 〔response-input-text-content-part, response-input-image-content-part, response-input-file-content-part, response-input-reasoning-text-content-part〕<br>可选 〔response-input-item〕<br>string 〔response-input-item / oneOf 1〕<br>array 〔response-input-item / oneOf 2〕 | 逐列核对类型、分支与约束 |
| `input.output.detail` | 未在本节索引定位 | 可选 · string · 枚举 ["low","high","original","auto"] 〔response-input-image-content-part〕 | 已有字段定义：DeepSeek Responses API |
| `input.output.file_id` | 未在本节索引定位 | 可选 · string 〔response-input-image-content-part〕<br>必填 · string 〔response-input-file-content-part〕 | 已有字段定义：DeepSeek Responses API |
| `input.output.image_url` | 未在本节索引定位 | 可选 · string 〔response-input-image-content-part〕 | 已有字段定义：DeepSeek Responses API |
| `input.output.text` | 未在本节索引定位 | 必填 · string 〔response-input-text-content-part, response-input-reasoning-text-content-part〕 | 已有字段定义：DeepSeek Responses API |
| `input.output.type` | 未在本节索引定位 | 必填 · string · 枚举 ["input_text","output_text"] 〔response-input-text-content-part〕<br>必填 · string · 枚举 ["input_image"] 〔response-input-image-content-part〕<br>必填 · string · 枚举 ["input_file"] 〔response-input-file-content-part〕<br>必填 · string · 枚举 ["reasoning_text"] 〔response-input-reasoning-text-content-part〕 | 已有字段定义：DeepSeek Responses API |
| `input.role` | string · 必填 〔L148〕 | 可选 · string · 枚举 ["user","assistant","system","developer"] 〔response-input-item〕 | 逐列核对类型、分支与约束 |
| `input.tools` | 未在本节索引定位 | 元素 · object 〔response-tool〕<br>可选 · array 〔response-input-item〕 | 已有字段定义：DeepSeek Responses API |
| `input.tools.description` | 未在本节索引定位 | 可选 · string 〔response-tool〕 | 已有字段定义：DeepSeek Responses API |
| `input.tools.execution` | 未在本节索引定位 | 可选 · string · 枚举 ["client"] 〔response-tool〕 | 已有字段定义：DeepSeek Responses API |
| `input.tools.name` | 未在本节索引定位 | 可选 · string 〔response-tool〕 | 已有字段定义：DeepSeek Responses API |
| `input.tools.parameters` | 未在本节索引定位 | object 〔function-parameters〕<br>可选 〔response-tool〕 | 已有字段定义：DeepSeek Responses API |
| `input.tools.type` | 未在本节索引定位 | 必填 · string · 枚举 ["function","custom","web_search","tool_search","deepseek_web_search","deepseek_read_url"] 〔response-tool〕 | 已有字段定义：DeepSeek Responses API |
| `input.type` | string · 必填 〔L157, L161, L164〕 | 可选 · string · 枚举 ["message","function_call","function_call_output","custom_tool_call","custom_tool_call_output","reasoning","web_search_call","tool_search_call","tool_search_output"] 〔response-input-item〕 | 逐列核对类型、分支与约束 |
| `instructions` | string · 可选 〔L146〕 | 可选 · string · nullable=true 〔create-response-request〕 | 逐列核对类型、分支与约束 |
| `max_output_tokens` | integer/null · 可选 〔L168〕 | 可选 · integer · nullable=true 〔create-response-request〕 | 逐列核对类型、分支与约束 |
| `max_tool_calls` | 未在本节索引定位 | 忽略入参 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `metadata` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `model` | string · 必填 〔L144〕 | 必填 · string · 枚举 ["deepseek-flash","deepseek-v4-pro"] 〔create-response-request〕 | 逐列核对类型、分支与约束 |
| `parallel_tool_calls` | 未在本节索引定位 | 忽略入参 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `previous_response_id` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `prompt` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `prompt_cache_key` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `prompt_cache_retention` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `reasoning` | 未在本节索引定位 | 可选 · object · nullable=true 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `reasoning.effort` | 未在本节索引定位 | 可选 · string · 枚举 ["none","low","high","max"] 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `safety_check` | 未在本节索引定位 | 可选 · object · nullable=true 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `safety_check.level` | 未在本节索引定位 | 必填 · string · 枚举 ["low","high"] 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `safety_identifier` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `service_tier` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `store` | boolean · 可选 〔L147〕 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 逐列核对类型、分支与约束 |
| `stream` | boolean/null · 可选 〔L182〕 | 可选 · boolean · nullable=true · 默认 false 〔create-response-request〕 | 逐列核对类型、分支与约束 |
| `stream_options` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `temperature` | float/null · 可选 · [0,2] 〔L172〕 | 可选 · number · ≥0 · ≤2 · 默认 1 · nullable=true 〔create-response-request〕 | 逐列核对类型、分支与约束 |
| `text` | 未在本节索引定位 | 可选 · object · nullable=true 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `text.format` | 未在本节索引定位 | 可选 · object 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `text.format.name` | 未在本节索引定位 | 可选 · string 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `text.format.schema` | 未在本节索引定位 | 可选 · object 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `text.format.type` | 未在本节索引定位 | 必填 · string · 枚举 ["text","json_object","json_schema"] 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `title` | 未在本节索引定位 | 可选 · object · nullable=true 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `title.enabled` | 未在本节索引定位 | 必填 · boolean 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `tool_choice` | string/object · 可选 〔L210〕 | 可选 · nullable=true 〔create-response-request〕<br>string · 枚举 ["none","auto","required"] 〔create-response-request / oneOf 1〕<br>object 〔create-response-request / oneOf 2〕 | 逐列核对类型、分支与约束 |
| `tool_choice.name` | string · 仅指定函数（named）时必填 〔H217〕 | 可选 · string 〔create-response-request / oneOf 2〕 | 逐列核对类型、分支与约束 |
| `tool_choice.type` | string · 仅指定函数（named）时必填 〔H216〕 | 必填 · string · 枚举 ["function"] 〔create-response-request / oneOf 2〕 | 逐列核对类型、分支与约束 |
| `tools` | object[]/null · 可选 〔L186〕 | 元素 · object 〔response-tool〕<br>可选 · array · nullable=true 〔create-response-request〕 | 逐列核对类型、分支与约束 |
| `tools.description` | string · 可选 〔L192〕 | 可选 · string 〔response-tool〕 | 逐列核对类型、分支与约束 |
| `tools.execution` | 未在本节索引定位 | 可选 · string · 枚举 ["client"] 〔response-tool〕 | 已有字段定义：DeepSeek Responses API |
| `tools.tools` | namespace 内嵌的函数工具数组 〔H186〕 | 本批未列同名命名空间路径 〔D compatibility · Tools〕 | 不可直接照搬华为工具定义。 |
| `tools.name` | string · 必填 〔L191〕 | 可选 · string 〔response-tool〕 | 逐列核对类型、分支与约束 |
| `tools.parameters` | object · 可选 〔L193〕 | object 〔function-parameters〕<br>可选 〔response-tool〕 | 逐列核对类型、分支与约束 |
| `tools.type` | string · 必填 〔L187〕 | 必填 · string · 枚举 ["function","custom","web_search","tool_search","deepseek_web_search","deepseek_read_url"] 〔response-tool〕 | 逐列核对类型、分支与约束 |
| `top_logprobs` | 未在本节索引定位 | 可选 · integer · ≥0 · ≤20 · nullable=true · 默认 null 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |
| `top_p` | float/null · 可选 · [0,1] 〔L177〕 | 可选 · number · ≥0 · ≤1 · nullable=true 〔create-response-request〕 | 逐列核对类型、分支与约束 |
| `truncation` | 未在本节索引定位 | 文档明确不支持；指南说明此类参数静默忽略 〔兼容指南·顶层请求参数〕 | 已有字段定义：DeepSeek Responses API |
| `user` | 未在本节索引定位 | 可选 〔create-response-request〕 | 已有字段定义：DeepSeek Responses API |

### 响应

| 字段或行为 | 华为 Responses API | DeepSeek Responses API | 差异与待测点 |
|---|---|---|---|
| `background` | boolean 〔L263〕 | 示例中出现 boolean；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `completed_at` | integer 〔L224〕 | 示例中出现 integer；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `content_filters` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `created_at` | integer 〔L223〕 | 必填 · integer 〔response〕 | 逐列核对类型、分支与约束 |
| `error` | null 〔L262〕 | 可选 · object · nullable=true 〔response〕 | 逐列核对类型、分支与约束 |
| `frequency_penalty` | 未在本节索引定位 | 示例中出现 number；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `id` | string 〔L221〕 | 必填 · string 〔response〕 | 逐列核对类型、分支与约束 |
| `incomplete_details` | object/null 〔L228〕 | 可选 · object · nullable=true 〔response〕 | 逐列核对类型、分支与约束 |
| `incomplete_details.reason` | string 〔L229〕 | 可选 · string · 枚举 ["max_output_tokens","content_filter"] 〔response〕 | 逐列核对类型、分支与约束 |
| `instructions` | string/null 〔L233〕 | 示例中出现 null；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `max_output_tokens` | 未在本节索引定位 | 示例中出现 integer；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `max_tool_calls` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `metadata` | object 〔L274〕 | 示例中出现 object；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `model` | string 〔L232〕 | 必填 · string 〔response〕 | 逐列核对类型、分支与约束 |
| `moderation` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `object` | string 〔L222〕 | 必填 · string · 枚举 ["response"] 〔response〕 | 逐列核对类型、分支与约束 |
| `output` | object[] 〔L234〕 | 元素 · object 〔response-output-item〕<br>必填 · array 〔response〕 | 逐列核对类型、分支与约束 |
| `output.action` | 未在本节索引定位 | 可选 · object 〔response-output-item〕 | 已有字段定义：DeepSeek Responses API |
| `output.arguments` | string 〔L253〕 | 可选 〔response-output-item〕<br>string 〔response-output-item / oneOf 1〕<br>object 〔response-output-item / oneOf 2〕 | 逐列核对类型、分支与约束 |
| `output.call_id` | string 〔L251〕 | 可选 · string 〔response-output-item〕 | 逐列核对类型、分支与约束 |
| `output.content` | object[] 〔L245〕 | 可选 · array 〔response-output-item〕<br>元素 · object 〔response-output-item〕 | 逐列核对类型、分支与约束 |
| `output.content.annotations` | array 〔L250〕 | 示例中出现 array；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `output.content.logprobs` | 未在本节索引定位 | 示例中出现 array；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `output.content.text` | string 〔L249〕 | 可选 · string 〔response-output-item〕 | 逐列核对类型、分支与约束 |
| `output.content.type` | string · message 项为 output_text，reasoning 项为 reasoning_text 〔H245–249〕 | 可选 · string · 枚举 ["output_text","reasoning_text"] 〔response-output-item〕 | 逐列核对类型、分支与约束 |
| `output.error` | 未在本节索引定位 | 可选 · object 〔response-output-item〕 | 已有字段定义：DeepSeek Responses API |
| `output.execution` | 未在本节索引定位 | 可选 · string · 枚举 ["client"] 〔response-output-item〕 | 已有字段定义：DeepSeek Responses API |
| `output.id` | string 〔L239〕 | 可选 · string 〔response-output-item〕 | 逐列核对类型、分支与约束 |
| `output.kind` | 未在本节索引定位 | string · 枚举 ["search","deep_search","read_link","image_search","deep_image_search"] 〔anthropic-deep-seek-web-tools-kind〕<br>可选 〔response-output-item〕 | 已有字段定义：DeepSeek Responses API |
| `output.name` | string 〔L252〕 | 可选 · string 〔response-output-item〕 | 逐列核对类型、分支与约束 |
| `output.page` | 未在本节索引定位 | 可选 · object 〔response-output-item〕 | 已有字段定义：DeepSeek Responses API |
| `output.phase` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `output.namespace` | 命名空间内的 function_call 项回显服务标识 〔H186〕 | 本批未说明该返回路径 | 按 output[] 项读取。 |
| `output.role` | string 〔L244〕 | 可选 · string · 枚举 ["assistant"] 〔response-output-item〕 | 逐列核对类型、分支与约束 |
| `output.signature` | 未在本节索引定位 | 可选 · string 〔response-output-item〕 | 已有字段定义：DeepSeek Responses API |
| `output.status` | string 〔L240〕 | 可选 · string · 枚举 ["in_progress","completed","incomplete"] 〔response-output-item〕 | 逐列核对类型、分支与约束 |
| `output.type` | string 〔L235〕 | 可选 · string · 枚举 ["message","reasoning","function_call","custom_tool_call","web_search_call","tool_search_call"] 〔response-output-item〕 | 逐列核对类型、分支与约束 |
| `parallel_tool_calls` | boolean 〔L265〕 | 固定 true 〔兼容指南·响应字段〕 | 逐列核对类型、分支与约束 |
| `presence_penalty` | 未在本节索引定位 | 示例中出现 number；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `previous_response_id` | 未在本节索引定位 | 固定 null 〔兼容指南·响应字段〕 | 已有字段定义：DeepSeek Responses API |
| `prompt_cache_key` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `prompt_cache_retention` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `reasoning` | object 〔L279〕 | 示例中出现 object；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `reasoning.effort` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `reasoning.summary` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `safety_identifier` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `service_tier` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `status` | string 〔L225〕 | 必填 · string · 枚举 ["in_progress","completed","incomplete","failed"] 〔response〕 | 逐列核对类型、分支与约束 |
| `store` | boolean 〔L264〕 | 固定 false 〔兼容指南·响应字段〕 | 逐列核对类型、分支与约束 |
| `temperature` | float 〔L272〕 | 示例中出现 number；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `text` | object 〔L275〕 | 示例中出现 object；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `text.format` | object 〔L276〕 | 示例中出现 object；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `text.format.type` | string 〔L277〕 | 示例中出现 string；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `text.verbosity` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `title` | 未在本节索引定位 | 可选 · string 〔response〕 | 已有字段定义：DeepSeek Responses API |
| `tool_choice` | string/object 〔L267〕 | 示例中出现 string；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `tools` | array 〔L266〕 | 示例中出现 array；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `top_logprobs` | 未在本节索引定位 | 示例中出现 integer；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |
| `top_p` | float 〔L273〕 | 示例中出现 number；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `truncation` | string 〔L278〕 | 示例中出现 string；约束未据此推定 〔API · 200 No streaming 示例〕 | 逐列核对类型、分支与约束 |
| `usage` | object 〔L254〕 | object · nullable=true 〔response-usage〕<br>可选 〔response〕 | 逐列核对类型、分支与约束 |
| `usage.input_tokens` | integer 〔L255〕 | 必填 · integer 〔response-usage〕 | 逐列核对类型、分支与约束 |
| `usage.input_tokens_details` | object 〔L258〕 | 可选 · object 〔response-usage〕 | 逐列核对类型、分支与约束 |
| `usage.input_tokens_details.cached_tokens` | integer 〔L259〕 | 可选 · integer 〔response-usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens` | integer 〔L256〕 | 必填 · integer 〔response-usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens_details` | object 〔L260〕 | 可选 · object 〔response-usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens_details.reasoning_tokens` | integer 〔L261〕 | 可选 · integer 〔response-usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens_details.safety_tokens` | 未在本节索引定位 | 可选 · integer · ≥0 〔response-usage〕 | 已有字段定义：DeepSeek Responses API |
| `usage.server_tool_use` | 未在本节索引定位 | 可选 · object 〔response-usage〕 | 已有字段定义：DeepSeek Responses API |
| `usage.server_tool_use.tool_fetch` | 未在本节索引定位 | 必填 · integer · ≥0 〔response-usage〕 | 已有字段定义：DeepSeek Responses API |
| `usage.server_tool_use.tool_image_search` | 未在本节索引定位 | 可选 · integer · ≥0 〔response-usage〕 | 已有字段定义：DeepSeek Responses API |
| `usage.server_tool_use.tool_search` | 未在本节索引定位 | 必填 · integer · ≥0 〔response-usage〕 | 已有字段定义：DeepSeek Responses API |
| `usage.total_tokens` | integer 〔L257〕 | 必填 · integer 〔response-usage〕 | 逐列核对类型、分支与约束 |
| `user` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · 200 No streaming 示例〕 | 已有字段定义：DeepSeek Responses API |

### 流式

| 字段或行为 | 华为 Responses API | DeepSeek Responses API | 差异与待测点 |
|---|---|---|---|
| `arguments` | string 〔L363〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `content_index` | integer 〔L358〕 | 示例中出现 integer；约束未据此推定 〔API · SSE response.content_part.added 示例〕 | 逐列核对类型、分支与约束 |
| `delta` | string 〔L360〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.output_text.delta 示例〕 | 逐列核对类型、分支与约束 |
| `item` | object 〔L337〕 | 示例中出现 object；约束未据此推定 〔API · SSE response.output_item.added 示例〕 | 逐列核对类型、分支与约束 |
| `item.content` | 表列 object/null；message 项的 done 示例为内容块数组 〔H349、736〕 | 示例中出现 array；约束未据此推定 〔API · SSE response.output_item.added 示例〕 | 逐列核对类型、分支与约束 |
| `item.content.annotations` | 表列 object/null，正文及示例为空数组 〔H354、736〕 | 示例中出现 array；约束未据此推定 〔API · SSE response.output_item.done 示例〕 | 逐列核对类型、分支与约束 |
| `item.content.logprobs` | 表列 string，message 项示例为数组 [] 〔H355、736〕 | 示例中出现 array；约束未据此推定 〔API · SSE response.output_item.done 示例〕 | 逐列核对类型、分支与约束 |
| `item.content.text` | string 〔L353〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.output_item.done 示例〕 | 逐列核对类型、分支与约束 |
| `item.content.type` | string 〔L350〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.output_item.done 示例〕 | 逐列核对类型、分支与约束 |
| `item.id` | string 〔L338〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.output_item.added 示例〕 | 逐列核对类型、分支与约束 |
| `item.phase` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · SSE response.output_item.added 示例〕 | 已有字段定义：DeepSeek Responses API |
| `item.role` | string 〔L348〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.output_item.added 示例〕 | 逐列核对类型、分支与约束 |
| `item.status` | string 〔L343〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.output_item.added 示例〕 | 逐列核对类型、分支与约束 |
| `item.type` | string 〔L339〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.output_item.added 示例〕 | 逐列核对类型、分支与约束 |
| `item_id` | string 〔L357〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.content_part.added 示例〕 | 逐列核对类型、分支与约束 |
| `logprobs` | array 〔L364〕 | 示例中出现 array；约束未据此推定 〔API · SSE response.output_text.delta 示例〕 | 逐列核对类型、分支与约束 |
| `name` | string 〔L362〕 | 未在本节索引定位 | 已有字段定义：华为 Responses API |
| `output_index` | integer 〔L356〕 | 示例中出现 integer；约束未据此推定 〔API · SSE response.output_item.added 示例〕 | 逐列核对类型、分支与约束 |
| `part` | object 〔L359〕 | 示例中出现 object；约束未据此推定 〔API · SSE response.content_part.added 示例〕 | 逐列核对类型、分支与约束 |
| `part.annotations` | 未在本节索引定位 | 示例中出现 array；约束未据此推定 〔API · SSE response.content_part.added 示例〕 | 已有字段定义：DeepSeek Responses API |
| `part.logprobs` | 未在本节索引定位 | 示例中出现 array；约束未据此推定 〔API · SSE response.content_part.added 示例〕 | 已有字段定义：DeepSeek Responses API |
| `part.text` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · SSE response.content_part.added 示例〕 | 已有字段定义：DeepSeek Responses API |
| `part.type` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · SSE response.content_part.added 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response` | object 〔L304〕 | 示例中出现 object；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.background` | 未在本节索引定位 | 示例中出现 boolean；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.completed` | 事件 〔L299〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.completed_at` | integer 〔L308〕 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.content_filters` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.content_part.added` | 事件 〔L292〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.content_part.done` | 事件 〔L297〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.created` | 事件 〔L287〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.created_at` | integer 〔L307〕 | 示例中出现 integer；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.custom_tool_call_input.delta` | 未在本节索引定位 | 事件 〔兼容指南·流式输出〕 | 已有字段定义：DeepSeek Responses API |
| `response.custom_tool_call_input.done` | 未在本节索引定位 | 事件 〔兼容指南·流式输出〕 | 已有字段定义：DeepSeek Responses API |
| `response.error` | null 〔L331〕 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.failed` | 未在本节索引定位 | 事件 〔兼容指南·流式输出〕 | 已有字段定义：DeepSeek Responses API |
| `response.frequency_penalty` | 未在本节索引定位 | 示例中出现 number；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.function_call_arguments.delta` | 事件 〔L294〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.function_call_arguments.done` | 事件 〔L295〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.id` | string 〔L305〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.in_progress` | 事件 〔L288〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.incomplete` | 未在本节索引定位 | 事件 〔兼容指南·流式输出〕 | 已有字段定义：DeepSeek Responses API |
| `response.incomplete_details` | object/null 〔L332〕 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.instructions` | string 〔L314〕 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.max_output_tokens` | 未在本节索引定位 | 示例中出现 integer；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.max_tool_calls` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.metadata` | 未在本节索引定位 | 示例中出现 object；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.model` | string 〔L313〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.moderation` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.object` | string 〔L306〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.output` | object[] 〔L315〕 | 示例中出现 array；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.output.content` | object[] 〔L325〕 | 示例中出现 array；约束未据此推定 〔API · SSE response.completed 示例〕 | 逐列核对类型、分支与约束 |
| `response.output.content.annotations` | object[] 〔L330〕 | 示例中出现 array；约束未据此推定 〔API · SSE response.completed 示例〕 | 逐列核对类型、分支与约束 |
| `response.output.content.logprobs` | 未在本节索引定位 | 示例中出现 array；约束未据此推定 〔API · SSE response.completed 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.output.content.text` | string 〔L329〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.completed 示例〕 | 逐列核对类型、分支与约束 |
| `response.output.content.type` | string 〔L326〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.completed 示例〕 | 逐列核对类型、分支与约束 |
| `response.output.id` | string 〔L320〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.completed 示例〕 | 逐列核对类型、分支与约束 |
| `response.output.phase` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · SSE response.completed 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.output.role` | string 〔L324〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.completed 示例〕 | 逐列核对类型、分支与约束 |
| `response.output.status` | string 〔L321〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.completed 示例〕 | 逐列核对类型、分支与约束 |
| `response.output.type` | string 〔L316〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.completed 示例〕 | 逐列核对类型、分支与约束 |
| `response.output_item.added` | 事件 〔L289〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.output_item.done` | 事件 〔L298〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.output_text.delta` | 事件 〔L293〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.output_text.done` | 事件 〔L296〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.parallel_tool_calls` | 未在本节索引定位 | 示例中出现 boolean；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.presence_penalty` | 未在本节索引定位 | 示例中出现 number；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.previous_response_id` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.prompt_cache_key` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.prompt_cache_retention` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.reasoning` | 未在本节索引定位 | 示例中出现 object；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.reasoning.effort` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.reasoning.summary` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.reasoning_text.delta` | 事件 〔L290〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.reasoning_text.done` | 事件 〔L291〕 | 事件 〔兼容指南·流式输出〕 | 逐列核对类型、分支与约束 |
| `response.safety_identifier` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.service_tier` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.status` | string 〔L309〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.store` | 未在本节索引定位 | 示例中出现 boolean；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.temperature` | float 〔L335〕 | 示例中出现 number；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.text` | 未在本节索引定位 | 示例中出现 object；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.text.format` | 未在本节索引定位 | 示例中出现 object；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.text.format.type` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.text.verbosity` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.tool_choice` | string/object 〔L334〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.tools` | array 〔L333〕 | 示例中出现 array；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.top_logprobs` | 未在本节索引定位 | 示例中出现 integer；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.top_p` | float 〔L336〕 | 示例中出现 number；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `response.truncation` | 未在本节索引定位 | 示例中出现 string；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.usage` | object，仅 response.completed 携带；首帧省略 〔H374、739–742〕 | 首帧为 null，正常完成帧为 object 〔D api:142、193〕 | 按事件读取最终用量。 |
| `response.usage.input_tokens` | integer，见完成帧示例 〔H374、739–742〕 | 示例中出现 integer；约束未据此推定 〔API · SSE response.completed 示例〕 | 按事件读取最终用量。 |
| `response.usage.input_tokens_details` | object，见完成帧示例 〔H374、739–742〕 | 示例中出现 object；约束未据此推定 〔API · SSE response.completed 示例〕 | 按事件读取最终用量。 |
| `response.usage.input_tokens_details.cached_tokens` | integer，见完成帧示例 〔H374、739–742〕 | 示例中出现 integer；约束未据此推定 〔API · SSE response.completed 示例〕 | 按事件读取最终用量。 |
| `response.usage.output_tokens` | integer，见完成帧示例 〔H374、739–742〕 | 示例中出现 integer；约束未据此推定 〔API · SSE response.completed 示例〕 | 按事件读取最终用量。 |
| `response.usage.output_tokens_details` | object，见完成帧示例 〔H374、739–742〕 | 示例中出现 object；约束未据此推定 〔API · SSE response.completed 示例〕 | 按事件读取最终用量。 |
| `response.usage.output_tokens_details.reasoning_tokens` | integer，见完成帧示例 〔H374、739–742〕 | 示例中出现 integer；约束未据此推定 〔API · SSE response.completed 示例〕 | 按事件读取最终用量。 |
| `response.usage.total_tokens` | integer，见完成帧示例 〔H374、739–742〕 | 示例中出现 integer；约束未据此推定 〔API · SSE response.completed 示例〕 | 按事件读取最终用量。 |
| `response.user` | 未在本节索引定位 | 示例中出现 null；约束未据此推定 〔API · SSE response.created 示例〕 | 已有字段定义：DeepSeek Responses API |
| `response.web_search_call.completed` | 未在本节索引定位 | 事件 〔兼容指南·流式输出〕 | 已有字段定义：DeepSeek Responses API |
| `response.web_search_call.in_progress` | 未在本节索引定位 | 事件 〔兼容指南·流式输出〕 | 已有字段定义：DeepSeek Responses API |
| `response.web_search_call.searching` | 未在本节索引定位 | 事件 〔兼容指南·流式输出〕 | 已有字段定义：DeepSeek Responses API |
| `sequence_number` | integer 〔L303〕 | 示例中出现 integer；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |
| `text` | string 〔L361〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.output_text.done 示例〕 | 逐列核对类型、分支与约束 |
| `type` | string 〔L302〕 | 示例中出现 string；约束未据此推定 〔API · SSE response.created 示例〕 | 逐列核对类型、分支与约束 |

## 证据来源

华为 H0、H1、H2、H3 对应下列官方 HTML。原登记 Markdown 本次返回 HTTP 403；HTML 证据为单独核对。L 为本次网页阅读行号，网页改版时可按章节与字段名定位。智谱 Z 与 DeepSeek D/G 的行号和 schema 名对应下列批次正文。

- H3 [华为 Responses API 官方字段表](https://support.huaweicloud.com/model-call-maas/model-call-036.html)

- [deepseek.responses.reference](https://api-docs.deepseek.com/zh-cn/api/create-response.md) · `deepseek/responses/api.md` · SHA-256 `81366839947ff58805e5662d83f067b8f4470b64869c7b2f67603626354db325`

- [deepseek.responses.compatibility-guide](https://api-docs.deepseek.com/zh-cn/guides/responses_api.md) · `deepseek/responses/compatibility.md` · SHA-256 `c6a4724e273a1096f6d5aaa86332457ac20165a0b0aa76088554b8e0a310ce45`

- [deepseek.chat.thinking_mode](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode.md) · `deepseek/common/thinking-mode.md` · SHA-256 `c2e5684064d385674cf1830f1007b3cc9172b2043307f88c7bcdb89e80440498`

- [deepseek.chat.tool_calls](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md) · `deepseek/common/tool-calls.md` · SHA-256 `046c2f53a0c8536f8f121b54e5a1ad8df4d92f359edf0765e9fbfbb75ee2181e`
