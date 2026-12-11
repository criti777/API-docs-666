# 华为与DeepSeek · Chat

文档对比日期为 2026-12-11。输入批次结束时间为 2026-12-11T04:02:57.163501+00:00。适用模型以各端官方页面为准。历史实测记录未随批次提供，用例状态均为待执行。

## 会影响接入的差异

| 字段或行为 | 华为 MaaS Chat V2 | 华为 OpenAI 兼容 Chat | DeepSeek Chat | 差异与待测点 |
|---|---|---|---|---|
| 接口和模型 | /v2/chat/completions | /openai/v1/chat/completions | 正式 /chat/completions；前缀续写要求 beta base URL | 华为列出 DeepSeek-V4.1-Flash-1017，DeepSeek 本批列 deepseek-flash、deepseek-v4-pro；跨端结果保留模型各自名称，避免推断权重一致。H0/H1 L129–146；D L5–16、209–220、1384–1394。 |
| 续写与模板 | 最后一条 assistant 的 prefix=true | 顶层 continue_final_message=true、add_generation_prompt=false | assistant.prefix=true，仅 Beta | 比较相同前缀输出并采集状态码；HTTP 403、模型授权失败和字段校验失败分开。H0 L201–205；H1 L224–232；D L1384–1394。 |
| 推理开关 | thinking.type 枚举 | chat_template_kwargs.thinking 布尔 | thinking.type 优先于 reasoning_effort；两者均省略默认思考 | 各调用显式开启/关闭，叠加矛盾配置观察优先级；记录是否提供思维链字段，无文本时保留未知。H0 L210–214、267–286；H1 L199–203、269–288；D L225–256。 |
| 采样 | temperature 0–2，top_p 0–1；默认值分模型 | 同前 | 思考模式温度不生效；top_p 为 (0,1]，schema 的 minimum=0 同时带 exclusiveMinimum=true。flash 思考模式低于 0.95 按 0.95；非思考恒 1；pro 思考按工具启用恒 0.95 或 1，非思考才用传入值 | 先测 top_p=0 的接收状况，再分模型、思考、工具状态测 0.5/0.95/1。单次自然语言输出无法证明采样值实际生效。H0 L235–244；H1 L233–242；D L352–392。 |
| token 预算 | max_tokens 和 max_completion_tokens 优先级/互斥受型号约束 | 同前 | D 声明 max_tokens 1–393216；省略时非思考 8K，思考 64K，effort=max 时 128K；上下文另有限制 | 短输入及只要求短答的提示，分别检查校验边界和短预算结束原因。H0 L215–234；H1 L204–223；D 请求 max_tokens。 |
| 惩罚项 | frequency_penalty 与 presence_penalty 须按模型读取；两项均不适用于 DeepSeek-V4.1-Flash-1017 和 GLM-5.4，openPangu-2.1-Pro 固定为 0 | 同前 | D 将两项标记 deprecated，传入无效果 | 把“接受”“是否有回显”“生效”分开记。H0 L250–259；H1 L244–253；D L512–523。 |
| 流式用量 | 最终额外块 choices=[] | 默认用量块同 V2，false 的说明矛盾 | 最终内容块 choices 长度 1，finish_reason 非空、usage 含总量。include_usage=true 时中间块 usage=null，false/省略时无该键。stream_options 随非流式请求按文档返回 400 | 用同一解析器回放原始 SSE 验证能兼容两类尾块；检查 [DONE]，并以非流式+选项作负控。H0 L260–265；H1 L259–267；D L810–835。 |
| 工具与思维链回放 | 请求表列 assistant.reasoning_content | assistant 消息表未单列同名输入 | 思考模式下携带 tools 的请求，后续请求要求完整回传 reasoning_content，即使该轮模型未调用工具；缺失官方说明会 400 | 在可复现的两轮对话中保留工具、模型、历史顺序，仅删该字段，收集第二轮错误及完整正控。H0 L192–200；H1 L188–198；D common/thinking-mode.md L130–142。 |
| 函数结构 | tool_choice 可按模型指定函数 | 同前 | 同样列 none/auto/required 及命名函数；函数 strict 为 Beta | 构造小型本地 schema 并核验返回 arguments 是否逐条符合。普通 200 无法证明 strict 生效。H0 L291–320；H1 L293–322；D L1516–1522、1524–1564。 |

保留原始请求中参数值、实际 HTTP 状态、SSE 事件顺序与终止原因，记录 SDK 自动补入的参数。保持同一提供方、接口、模型、思考模式和工具开关，再比较有无字段。用量结构、响应字段和生成长度足以判定的项目无需从单次文风变化推断语义。

## 实测交接

用原始 HTTP 在每个接口分别建立正控。最小请求为 `{"model":"<本端可用模型>","messages":[{"role":"user","content":"只回复 OK"}],"stream":false}`。使用双方可用的相同模型版本时记下部署，无法对齐时按各自模型报告。

| 用例 ID | 场景 | 操作与判据 |
|---|---|---|
| DC-ROUTE | 接口和模型 | 华为列出 DeepSeek-V4.1-Flash-1017，DeepSeek 本批列 deepseek-flash、deepseek-v4-pro；跨端结果保留模型各自名称，避免推断权重一致。H0/H1 L129–146；D L5–16、209–220、1384–1394。 |
| DC-PREFIX | 续写与模板 | 比较相同前缀输出并采集状态码；HTTP 403、模型授权失败和字段校验失败分开。H0 L201–205；H1 L224–232；D L1384–1394。 |
| DC-THINK | 推理开关 | 各调用显式开启/关闭，叠加矛盾配置观察优先级；记录是否提供思维链字段，无文本时保留未知。H0 L210–214、267–286；H1 L199–203、269–288；D L225–256。 |
| DC-SAMPLING | 采样 | 先测 top_p=0 的接收状况，再分模型、思考、工具状态测 0.5/0.95/1。单次自然语言输出无法证明采样值实际生效。H0 L235–244；H1 L233–242；D L352–392。 |
| DC-TOKENS | token 预算 | 短输入及只要求短答的提示，分别检查校验边界和短预算结束原因。H0 L215–234；H1 L204–223；D 请求 max_tokens。 |
| DC-PENALTY | 惩罚项 | 把“接受”“是否有回显”“生效”分开记。H0 L250–259；H1 L244–253；D L512–523。 |
| DC-USAGE | 流式用量 | 用同一解析器回放原始 SSE 验证能兼容两类尾块；检查 [DONE]，并以非流式+选项作负控。H0 L260–265；H1 L259–267；D L810–835。 |
| DC-REPLAY | 工具与思维链回放 | 在可复现的两轮对话中保留工具、模型、历史顺序，仅删该字段，收集第二轮错误及完整正控。H0 L192–200；H1 L188–198；D common/thinking-mode.md L130–142。 |
| DC-TOOLS | 函数结构 | 构造小型本地 schema 并核验返回 arguments 是否逐条符合。普通 200 无法证明 strict 生效。H0 L291–320；H1 L293–322；D L1516–1522、1524–1564。 |

每次记录用例 ID、来源批次、厂商、接口和区域、实际请求/响应模型、SDK 或原始 HTTP、思考与工具模式、时间、脱敏请求、响应或 SSE 原帧。区分拒绝、接受但效果未判定、可观察效果。关联历史记录时附原用例与原始证据位置；缺关键条件时标为待复现。

离线回放 DC-USAGE：读取 H0 L499–502、H1 L502–506 和 D api:96–120 的 `data:` 负载。三例均以 `[DONE]` 结束，前一块的 `choices` 长度依次为 0、0、1，`usage.total_tokens` 依次为 23、134、18。DC-REPLAY 的在线正控应原样追加 assistant 消息，客户端工具结果写入 `role=tool` 的 `messages[].tool_call_id`，与该次 `tool_calls[].id` 配对；保留思考模式和 tools，只删除 `reasoning_content` 做负控（D thinking-mode · 工具调用，D api · 工具消息）。

## 逐字段索引

同一字段在请求、同步响应、流式响应中分别列出。路径用点号连接，数组元素沿用字段名；联合类型以单元格里的 schema 名或华为原表行号定位分支。“必填”指所在对象分支。索引只列结构化定义，描述中的生效条件及文档冲突见前两节。“未在本节索引定位”需回查正文或指南。

### 请求

| 字段或行为 | 华为 MaaS Chat V2 | 华为 OpenAI 兼容 Chat | DeepSeek Chat | 差异与待测点 |
|---|---|---|---|---|
| `add_generation_prompt` | 未在本节索引定位 | boolean · 可选 〔L229〕 | 未在本节索引定位 | 已有字段定义：华为 OpenAI 兼容 Chat |
| `chat_template_kwargs` | 未在本节索引定位 | object · 可选 〔L199〕 | 未在本节索引定位 | 已有字段定义：华为 OpenAI 兼容 Chat |
| `chat_template_kwargs.thinking` | 未在本节索引定位 | boolean · 可选 〔L200〕 | 未在本节索引定位 | 已有字段定义：华为 OpenAI 兼容 Chat |
| `continue_final_message` | 未在本节索引定位 | boolean · 可选 〔L224〕 | 未在本节索引定位 | 已有字段定义：华为 OpenAI 兼容 Chat |
| `frequency_penalty` | number/null · 可选 · [-2,2]；DeepSeek-V4.1-Flash-1017、GLM-5.4 不支持，openPangu-2.1-Pro 固定为 0 〔L250〕 | number/null · 可选 · [-2,2]；DeepSeek-V4.1-Flash-1017、GLM-5.4 不支持，openPangu-2.1-Pro 固定为 0 〔L244〕 | 可选 · deprecated=true 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `logprobs` | boolean/null · 可选，默认 false；GLM-5.4 不支持 〔L246〕 | boolean/null · 可选，默认 false；GLM-5.4 不支持 〔L254〕 | 可选 · boolean · 默认 false · nullable=true 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `max_completion_tokens` | integer/null · 可选 〔L215〕 | integer/null · 可选 〔L204〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `max_tokens` | integer/null · 可选 〔L225〕 | integer/null · 可选 〔L214〕 | 可选 · exclusiveMinimum=true · integer · nullable=true 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `messages` | object[] · 必填 〔L151〕 | object[] · 必填 〔L151〕 | 元素 · object 〔chat-completion-request-system-message, chat-completion-request-user-message, chat-completion-request-assistant-message, chat-completion-request-tool-message, chat-completion-request-latest-reminder-message〕<br>必填 · array · 最少项 1 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `messages.content` | string/object[] · 必填 〔L153, L157, L193, L209〕 | string/object[] · 必填 〔L153, L185, L189, L198〕 | 必填 · string 〔chat-completion-request-system-message, chat-completion-request-latest-reminder-message〕<br>元素 · object 〔chat-completion-request-content-part-text, chat-completion-request-content-part-image, chat-completion-request-content-part-file〕<br>必填 〔chat-completion-request-user-message, chat-completion-request-tool-message〕<br>string 〔chat-completion-request-user-message / oneOf 1, chat-completion-request-tool-message / oneOf 1〕<br>array · 最少项 1 〔chat-completion-request-user-message / oneOf 2, chat-completion-request-tool-message / oneOf 2〕<br>必填 · nullable=true · string 〔chat-completion-request-assistant-message〕 | 逐列核对类型、分支与约束 |
| `messages.content.file_data` | 未在本节索引定位 | 未在本节索引定位 | 可选 · string 〔chat-completion-request-content-part-file〕 | 已有字段定义：DeepSeek Chat |
| `messages.content.file_id` | 未在本节索引定位 | 未在本节索引定位 | 可选 · string 〔chat-completion-request-content-part-file〕 | 已有字段定义：DeepSeek Chat |
| `messages.content.filename` | 未在本节索引定位 | 未在本节索引定位 | 可选 · string 〔chat-completion-request-content-part-file〕 | 已有字段定义：DeepSeek Chat |
| `messages.content.image_url` | object · content.type=image_url 时必填 〔L163〕 | object · content.type=image_url 时必填 〔L156〕 | 必填 · object 〔chat-completion-request-content-part-image〕 | 逐列核对类型、分支与约束 |
| `messages.content.image_url.detail` | 未在本节索引定位 | 未在本节索引定位 | 可选 · string · 枚举 ["low","high","original","auto"] 〔chat-completion-request-content-part-image〕 | 已有字段定义：DeepSeek Chat |
| `messages.content.image_url.url` | string · 可选 〔L168〕 | string · 可选 〔L160〕 | 必填 · string 〔chat-completion-request-content-part-image〕 | 逐列核对类型、分支与约束 |
| `messages.content.text` | string · 必填 〔L155, L162〕 | string · 必填 〔L155, L187〕 | 必填 · string 〔chat-completion-request-content-part-text〕 | 逐列核对类型、分支与约束 |
| `messages.content.type` | string · 必填 〔L154, L158〕 | string · 必填 〔L154, L186〕 | 必填 · string · 枚举 ["text"] 〔chat-completion-request-content-part-text〕<br>必填 · string · 枚举 ["image_url"] 〔chat-completion-request-content-part-image〕<br>必填 · string · 枚举 ["file"] 〔chat-completion-request-content-part-file〕 | 逐列核对类型、分支与约束 |
| `messages.name` | 未在本节索引定位 | 未在本节索引定位 | 可选 · string 〔chat-completion-request-system-message, chat-completion-request-user-message, chat-completion-request-assistant-message〕 | 已有字段定义：DeepSeek Chat |
| `messages.prefix` | boolean · 可选 〔L201〕 | 未在本节索引定位 | 可选 · bool 〔chat-completion-request-assistant-message〕 | 已有字段定义：华为 MaaS Chat V2、DeepSeek Chat |
| `messages.reasoning_content` | string · 可选 〔L194〕 | 未在本节索引定位 | 可选 · nullable=true · string 〔chat-completion-request-assistant-message〕 | 已有字段定义：华为 MaaS Chat V2、DeepSeek Chat |
| `messages.role` | string · 必填 〔L152, L156, L192, L207〕 | string · 必填 〔L152, L184, L188, L196〕 | 必填 · string · 枚举 ["system"] 〔chat-completion-request-system-message〕<br>必填 · string · 枚举 ["user"] 〔chat-completion-request-user-message〕<br>必填 · string · 枚举 ["assistant"] 〔chat-completion-request-assistant-message〕<br>必填 · string · 枚举 ["tool"] 〔chat-completion-request-tool-message〕<br>必填 · string · 枚举 ["latest_reminder"] 〔chat-completion-request-latest-reminder-message〕 | 逐列核对类型、分支与约束 |
| `messages.server_tool_calls` | 未在本节索引定位 | 未在本节索引定位 | 可选 · array 〔chat-completion-request-assistant-message〕<br>元素 · object 〔chat-completion-request-assistant-message〕 | 已有字段定义：DeepSeek Chat |
| `messages.tool_call_id` | string · role=tool 时必填 〔L208〕 | string · role=tool 时必填 〔L197〕 | 必填 · string 〔chat-completion-request-tool-message〕 | 逐列核对类型、分支与约束 |
| `messages.tool_calls` | array · 可选 〔L195〕 | array · role=tool 时必填 〔L190〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `messages.tool_calls.function` | object · 必填 〔L198〕 | object · 必填 〔L193〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `messages.tool_calls.function.arguments` | string · 必填 〔L199〕 | string · role=tool 时必填 〔L194〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `messages.tool_calls.function.name` | string · 必填 〔L200〕 | string · role=tool 时必填 〔L195〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `messages.tool_calls.id` | string · role=tool 时必填 〔L196〕 | string · role=tool 时必填 〔L191〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `messages.tool_calls.type` | string · 必填 〔L197〕 | string · role=tool 时必填 〔L192〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `model` | string · 必填 〔L150〕 | string · 必填 〔L150〕 | 必填 · string · 枚举 ["deepseek-flash","deepseek-v4-pro"] 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `presence_penalty` | number/null · 可选 · [-2,2]；DeepSeek-V4.1-Flash-1017、GLM-5.4 不支持，openPangu-2.1-Pro 固定为 0 〔L255〕 | number/null · 可选 · [-2,2]；DeepSeek-V4.1-Flash-1017、GLM-5.4 不支持，openPangu-2.1-Pro 固定为 0 〔L249〕 | 可选 · deprecated=true 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `reasoning_effort` | string · 可选 〔L267〕 | string · 可选 〔L269〕 | 可选 · string · 枚举 ["none","low","high","max"] 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `response_format` | 未在本节索引定位 | 未在本节索引定位 | 可选 · object · nullable=true 〔create-chat-completion-request〕 | 已有字段定义：DeepSeek Chat |
| `response_format.type` | 未在本节索引定位 | 未在本节索引定位 | 必填 · string · 枚举 ["text","json_object"] 〔create-chat-completion-request〕 | 已有字段定义：DeepSeek Chat |
| `safety_check` | 未在本节索引定位 | 未在本节索引定位 | 可选 · object · nullable=true 〔create-chat-completion-request〕 | 已有字段定义：DeepSeek Chat |
| `safety_check.level` | 未在本节索引定位 | 未在本节索引定位 | 必填 · string · 枚举 ["low","high"] 〔create-chat-completion-request〕 | 已有字段定义：DeepSeek Chat |
| `stop` | string/string[]/null · 可选 〔L266〕 | string / string[] / null · 可选 〔L268〕 | 可选 · nullable=true · 默认 null 〔create-chat-completion-request〕<br>string · nullable=true 〔create-chat-completion-request / oneOf 1〕<br>array · 最少项 1 · 最多项 16 〔create-chat-completion-request / oneOf 2〕<br>元素 · string 〔create-chat-completion-request / oneOf 2〕 | 逐列核对类型、分支与约束 |
| `stream` | boolean/null · 可选 〔L260〕 | boolean/null · 可选 〔L259〕 | 可选 · boolean · nullable=true · 默认 false 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `stream_options` | object/null · 可选 〔L264〕 | object/null · 可选 〔L263〕 | object · nullable=true · 默认 null 〔chat-completion-stream-options〕<br>可选 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `stream_options.chunk_include_usage` | boolean · 默认 false，仅 GLM-5.4 支持逐块累计 〔H0 L287–290〕 | boolean · 默认 false，仅 GLM-5.4 支持逐块累计 〔H1 L289–292〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `stream_options.include_usage` | boolean · 可选 〔L265〕 | boolean · 可选 〔L264〕 | 可选 · boolean 〔chat-completion-stream-options〕 | 逐列核对类型、分支与约束 |
| `temperature` | float/null · 可选 · [0,2] 〔L235〕 | float/null · 可选 · [0,2] 〔L233〕 | 可选 · number · ≥0 · ≤2 · 默认 1 · nullable=true 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `thinking` | object · 可选 〔L210〕 | 未在本节索引定位 | 可选 · object · nullable=true 〔create-chat-completion-request〕 | 已有字段定义：华为 MaaS Chat V2、DeepSeek Chat |
| `thinking.type` | string · 必填 〔L211〕 | 未在本节索引定位 | 必填 · string · 枚举 ["enabled","disabled"] 〔create-chat-completion-request〕 | 已有字段定义：华为 MaaS Chat V2、DeepSeek Chat |
| `title` | 未在本节索引定位 | 未在本节索引定位 | 可选 · object · nullable=true 〔create-chat-completion-request〕 | 已有字段定义：DeepSeek Chat |
| `title.enabled` | 未在本节索引定位 | 未在本节索引定位 | 必填 · boolean 〔create-chat-completion-request〕 | 已有字段定义：DeepSeek Chat |
| `tool_choice` | string/object · 可选 〔L309〕 | string/object · 可选 〔L311〕 | string · 枚举 ["none","auto","required"] 〔chat-completion-tool-choice〕<br>object 〔chat-completion-named-tool-choice〕<br>["string","object"] · nullable=true 〔chat-completion-tool-choice-option〕<br>可选 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `tool_choice.function` | object · 必填 〔L319〕 | object · 必填 〔L321〕 | 必填 · object 〔chat-completion-named-tool-choice〕 | 逐列核对类型、分支与约束 |
| `tool_choice.function.name` | string · 必填 〔L320〕 | string · 必填 〔L322〕 | 必填 · string 〔chat-completion-named-tool-choice〕 | 逐列核对类型、分支与约束 |
| `tool_choice.type` | string · 必填 〔L318〕 | string · 必填 〔L320〕 | 必填 · string · 枚举 ["function"] 〔chat-completion-named-tool-choice〕 | 逐列核对类型、分支与约束 |
| `tools` | object[]/null · 可选 〔L291〕 | object[]/null · 可选 〔L293〕 | 元素 · object 〔chat-completion-tool, chat-completion-deep-seek-web-search-tool, chat-completion-deep-seek-read-url-tool〕<br>可选 · array · nullable=true 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `tools.function` | object · 必填 〔L293〕 | object · 必填 〔L295〕 | object 〔function-object〕<br>必填 〔chat-completion-tool〕 | 逐列核对类型、分支与约束 |
| `tools.function.description` | string · 可选 〔L295〕 | string · 可选 〔L297〕 | 可选 · string 〔function-object〕 | 逐列核对类型、分支与约束 |
| `tools.function.name` | string · 必填 〔L294〕 | string · 必填 〔L296〕 | 必填 · string 〔function-object〕 | 逐列核对类型、分支与约束 |
| `tools.function.parameters` | object · 可选 〔L296〕 | object · 可选 〔L298〕 | object 〔function-parameters〕<br>可选 〔function-object〕 | 逐列核对类型、分支与约束 |
| `tools.function.strict` | 未在本节索引定位 | 未在本节索引定位 | 可选 · boolean · 默认 false 〔function-object〕 | 已有字段定义：DeepSeek Chat |
| `tools.type` | string · 必填 〔L292〕 | string · 必填 〔L294〕 | 必填 · string · 枚举 ["function"] 〔chat-completion-tool〕<br>必填 · string · 枚举 ["deepseek_web_search"] 〔chat-completion-deep-seek-web-search-tool〕<br>必填 · string · 枚举 ["deepseek_read_url"] 〔chat-completion-deep-seek-read-url-tool〕 | 逐列核对类型、分支与约束 |
| `top_k` | integer · 1–2147483647 · GLM-5.4 不支持；未列默认值 〔L245〕 | integer · 1–2147483647 · GLM-5.4 不支持；默认 20 〔L243〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `top_logprobs` | 未在本节索引定位 | 未在本节索引定位 | 可选 · integer · ≥0 · ≤20 · nullable=true · 默认 null；指定 top_logprobs 时须设 logprobs=true 〔create-chat-completion-request · top_logprobs〕 | 已有字段定义：DeepSeek Chat |
| `top_p` | float/null · 可选 · [0,1] 〔L241〕 | float/null · 可选 · [0,1] 〔L239〕 | 可选 · number · >0 · ≤1 · nullable=true 〔create-chat-completion-request〕 | 逐列核对类型、分支与约束 |
| `user_id` | 未在本节索引定位 | 未在本节索引定位 | 可选 〔create-chat-completion-request〕 | 已有字段定义：DeepSeek Chat |

### 响应

| 字段或行为 | 华为 MaaS Chat V2 | 华为 OpenAI 兼容 Chat | DeepSeek Chat | 差异与待测点 |
|---|---|---|---|---|
| `choices` | object[] 〔L329〕 | object[] 〔L331〕 | 必填 · array 〔create-chat-completion-response〕<br>元素 · object 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `choices.finish_reason` | string 〔L330〕 | string 〔L332〕 | 必填 · string · 枚举 ["stop","length","content_filter","tool_calls","insufficient_system_resource","aborted"] 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `choices.index` | integer 〔L334〕 | integer 〔L336〕 | 必填 · integer 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs` | object/null 〔L347〕 | object/null 〔L349〕 | 必填 · object · nullable=true 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs.content` | object[]/null 〔L348〕 | object[]/null 〔L350〕 | 元素 · object 〔chat-completion-token-logprob〕<br>必填 · array · nullable=true 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs.content.bytes` | integer[]/null 〔L351〕 | integer[]/null 〔L353〕 | 必填 · array · nullable=true 〔chat-completion-token-logprob〕<br>元素 · integer 〔chat-completion-token-logprob〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs.content.logprob` | float 〔L350〕 | float 〔L352〕 | 必填 · number 〔chat-completion-token-logprob〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs.content.token` | string 〔L349〕 | string 〔L351〕 | 必填 · string 〔chat-completion-token-logprob〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs.content.top_logprobs` | 未在本节索引定位 | 未在本节索引定位 | 必填 · array 〔chat-completion-token-logprob〕<br>元素 · object 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.content.top_logprobs.bytes` | 未在本节索引定位 | 未在本节索引定位 | 必填 · array · nullable=true 〔chat-completion-token-logprob〕<br>元素 · integer 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.content.top_logprobs.logprob` | 未在本节索引定位 | 未在本节索引定位 | 必填 · number 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.content.top_logprobs.token` | 未在本节索引定位 | 未在本节索引定位 | 必填 · string 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content` | 未在本节索引定位 | 未在本节索引定位 | 元素 · object 〔chat-completion-token-logprob〕<br>可选 · array · nullable=true 〔create-chat-completion-response〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.bytes` | 未在本节索引定位 | 未在本节索引定位 | 必填 · array · nullable=true 〔chat-completion-token-logprob〕<br>元素 · integer 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.logprob` | 未在本节索引定位 | 未在本节索引定位 | 必填 · number 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.token` | 未在本节索引定位 | 未在本节索引定位 | 必填 · string 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.top_logprobs` | 未在本节索引定位 | 未在本节索引定位 | 必填 · array 〔chat-completion-token-logprob〕<br>元素 · object 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.top_logprobs.bytes` | 未在本节索引定位 | 未在本节索引定位 | 必填 · array · nullable=true 〔chat-completion-token-logprob〕<br>元素 · integer 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.top_logprobs.logprob` | 未在本节索引定位 | 未在本节索引定位 | 必填 · number 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.top_logprobs.token` | 未在本节索引定位 | 未在本节索引定位 | 必填 · string 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.message` | object 〔L335〕 | object 〔L337〕 | object 〔chat-completion-response-message〕<br>必填 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `choices.message.annotations` | 未在本节索引定位 | 未在本节索引定位 | 可选 · array 〔chat-completion-response-message〕<br>元素 · object 〔chat-completion-response-message〕 | 已有字段定义：DeepSeek Chat |
| `choices.message.content` | string 〔L339〕 | string 〔L341〕 | 必填 · string · nullable=true 〔chat-completion-response-message〕 | 逐列核对类型、分支与约束 |
| `choices.message.reasoning_content` | string/null 〔L340〕 | string/null 〔L342〕 | 可选 · string · nullable=true 〔chat-completion-response-message〕 | 逐列核对类型、分支与约束 |
| `choices.message.refusal` | 未在本节索引定位 | 未在本节索引定位 | 可选 · string 〔chat-completion-response-message〕 | 已有字段定义：DeepSeek Chat |
| `choices.message.role` | string 〔L336〕 | string 〔L338〕 | 必填 · string · 枚举 ["assistant"] 〔chat-completion-response-message〕 | 逐列核对类型、分支与约束 |
| `choices.message.server_tool_calls` | 未在本节索引定位 | 未在本节索引定位 | 可选 · array 〔chat-completion-response-message〕<br>元素 · object 〔chat-completion-response-message〕 | 已有字段定义：DeepSeek Chat |
| `choices.message.title` | 未在本节索引定位 | 未在本节索引定位 | 可选 · string 〔chat-completion-response-message〕 | 已有字段定义：DeepSeek Chat |
| `choices.message.tool_calls` | object[]/null 〔L341〕 | object[]/null 〔L343〕 | 元素 · object 〔chat-completion-message-tool-call〕<br>array 〔chat-completion-message-tool-calls〕<br>可选 〔chat-completion-response-message〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls.function` | object 〔L344〕 | object 〔L346〕 | 必填 · object 〔chat-completion-message-tool-call〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls.function.arguments` | string 〔L346〕 | string 〔L348〕 | 必填 · string 〔chat-completion-message-tool-call〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls.function.name` | string 〔L345〕 | string 〔L347〕 | 必填 · string 〔chat-completion-message-tool-call〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls.id` | string 〔L342〕 | string 〔L344〕 | 必填 · string 〔chat-completion-message-tool-call〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls.type` | string 〔L343〕 | string 〔L345〕 | 必填 · string · 枚举 ["function"] 〔chat-completion-message-tool-call〕 | 逐列核对类型、分支与约束 |
| `created` | integer 〔L325〕 | integer 〔L327〕 | 必填 · integer 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `id` | string 〔L326〕 | string 〔L328〕 | 必填 · string 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `model` | string 〔L327〕 | string 〔L329〕 | 必填 · string 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `object` | string 〔L328〕 | string 〔L330〕 | 必填 · string · 枚举 ["chat.completion"] 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `service_tier` | string 〔L360〕 | string 〔L362〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `system_fingerprint` | 未在本节索引定位 | 未在本节索引定位 | 必填 · string 〔create-chat-completion-response〕 | 已有字段定义：DeepSeek Chat |
| `usage` | object 〔L352〕 | object 〔L354〕 | object 〔completion-usage〕<br>可选 〔create-chat-completion-response〕 | 逐列核对类型、分支与约束 |
| `usage.completion_tokens` | integer 〔L353〕 | integer 〔L355〕 | 必填 · integer 〔completion-usage〕 | 逐列核对类型、分支与约束 |
| `usage.completion_tokens_details` | object 〔L356〕 | object 〔L358〕 | 可选 · object 〔completion-usage〕 | 逐列核对类型、分支与约束 |
| `usage.completion_tokens_details.reasoning_tokens` | integer 〔L357〕 | integer 〔L359〕 | 可选 · integer 〔completion-usage〕 | 逐列核对类型、分支与约束 |
| `usage.completion_tokens_details.safety_tokens` | 未在本节索引定位 | 未在本节索引定位 | 可选 · integer · ≥0 〔completion-usage〕 | 已有字段定义：DeepSeek Chat |
| `usage.prompt_cache_hit_tokens` | 未在本节索引定位 | 未在本节索引定位 | 必填 · integer 〔completion-usage〕 | 已有字段定义：DeepSeek Chat |
| `usage.prompt_cache_miss_tokens` | 未在本节索引定位 | 未在本节索引定位 | 必填 · integer 〔completion-usage〕 | 已有字段定义：DeepSeek Chat |
| `usage.prompt_tokens` | integer 〔L354〕 | integer 〔L356〕 | 必填 · integer 〔completion-usage〕 | 逐列核对类型、分支与约束 |
| `usage.prompt_tokens_details` | object 〔L358〕 | object 〔L360〕 | 必填 · object 〔completion-usage〕 | 逐列核对类型、分支与约束 |
| `usage.prompt_tokens_details.cached_tokens` | integer 〔L359〕 | integer 〔L361〕 | 可选 · integer 〔completion-usage〕 | 逐列核对类型、分支与约束 |
| `usage.server_tool_use` | 未在本节索引定位 | 未在本节索引定位 | 可选 · object 〔completion-usage〕 | 已有字段定义：DeepSeek Chat |
| `usage.server_tool_use.tool_fetch` | 未在本节索引定位 | 未在本节索引定位 | 可选 · integer · ≥0 〔completion-usage〕 | 已有字段定义：DeepSeek Chat |
| `usage.server_tool_use.tool_image_search` | 未在本节索引定位 | 未在本节索引定位 | 可选 · integer · ≥0 〔completion-usage〕 | 已有字段定义：DeepSeek Chat |
| `usage.server_tool_use.tool_search` | 未在本节索引定位 | 未在本节索引定位 | 可选 · integer · ≥0 〔completion-usage〕 | 已有字段定义：DeepSeek Chat |
| `usage.total_tokens` | integer 〔L355〕 | integer 〔L357〕 | 必填 · integer 〔completion-usage〕 | 逐列核对类型、分支与约束 |

### 流式

| 字段或行为 | 华为 MaaS Chat V2 | 华为 OpenAI 兼容 Chat | DeepSeek Chat | 差异与待测点 |
|---|---|---|---|---|
| `choices` | object[] 〔L369〕 | object[] 〔L371〕 | 必填 · array 〔create-chat-completion-stream-response〕<br>元素 · object 〔create-chat-completion-stream-response〕 | 逐列核对类型、分支与约束 |
| `choices.delta` | object 〔L375〕 | object 〔L377〕 | object 〔chat-completion-stream-response-delta〕<br>必填 〔create-chat-completion-stream-response〕 | 逐列核对类型、分支与约束 |
| `choices.delta.annotations` | 未在本节索引定位 | 未在本节索引定位 | 可选 · array 〔chat-completion-stream-response-delta〕<br>元素 · object 〔chat-completion-stream-response-delta〕 | 已有字段定义：DeepSeek Chat |
| `choices.delta.content` | string 〔L379〕 | string 〔L381〕 | 可选 · string · nullable=true 〔chat-completion-stream-response-delta〕 | 逐列核对类型、分支与约束 |
| `choices.delta.reasoning_content` | string/null 〔L380〕 | string/null 〔L382〕 | 可选 · string · nullable=true 〔chat-completion-stream-response-delta〕 | 逐列核对类型、分支与约束 |
| `choices.delta.refusal` | 未在本节索引定位 | 未在本节索引定位 | 可选 · string 〔chat-completion-stream-response-delta〕 | 已有字段定义：DeepSeek Chat |
| `choices.delta.role` | string 〔L376〕 | string 〔L378〕 | 可选 · string · 枚举 ["assistant"] 〔chat-completion-stream-response-delta〕 | 逐列核对类型、分支与约束 |
| `choices.delta.server_tool_calls` | 未在本节索引定位 | 未在本节索引定位 | 可选 · array 〔chat-completion-stream-response-delta〕<br>元素 · object 〔chat-completion-stream-response-delta〕 | 已有字段定义：DeepSeek Chat |
| `choices.delta.title` | 未在本节索引定位 | 未在本节索引定位 | 可选 · string 〔chat-completion-stream-response-delta〕 | 已有字段定义：DeepSeek Chat |
| `choices.delta.tool_calls` | object[]/null 〔L381〕 | object[]/null 〔L383〕 | 元素 · object 〔chat-completion-message-tool-call-chunk〕<br>可选 · array 〔chat-completion-stream-response-delta〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls.function` | object 〔L384〕 | object 〔L386〕 | 可选 · object 〔chat-completion-message-tool-call-chunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls.function.arguments` | string 〔L386〕 | string 〔L388〕 | 可选 · string 〔chat-completion-message-tool-call-chunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls.function.name` | string 〔L385〕 | string 〔L387〕 | 可选 · string 〔chat-completion-message-tool-call-chunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls.id` | string 〔L382〕 | string 〔L384〕 | 可选 · string 〔chat-completion-message-tool-call-chunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls.index` | 未在本节索引定位 | 未在本节索引定位 | 必填 · integer 〔chat-completion-message-tool-call-chunk〕 | 已有字段定义：DeepSeek Chat |
| `choices.delta.tool_calls.type` | string 〔L383〕 | string 〔L385〕 | 可选 · string · 枚举 ["function"] 〔chat-completion-message-tool-call-chunk〕 | 逐列核对类型、分支与约束 |
| `choices.finish_reason` | string 〔L370〕 | string 〔L372〕 | 必填 · string · 枚举 ["stop","length","content_filter","tool_calls","insufficient_system_resource","aborted"] · nullable=true 〔create-chat-completion-stream-response〕 | 逐列核对类型、分支与约束 |
| `choices.index` | integer 〔L374〕 | integer 〔L376〕 | 必填 · integer 〔create-chat-completion-stream-response〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs` | object/null 〔L387〕 | object/null 〔L389〕 | 可选 · object · nullable=true 〔create-chat-completion-stream-response〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs.content` | object[]/null 〔L388〕 | object[]/null 〔L390〕 | 元素 · object 〔chat-completion-token-logprob〕<br>必填 · array · nullable=true 〔create-chat-completion-stream-response〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs.content.bytes` | integer[]/null 〔L391〕 | integer[]/null 〔L393〕 | 必填 · array · nullable=true 〔chat-completion-token-logprob〕<br>元素 · integer 〔chat-completion-token-logprob〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs.content.logprob` | float 〔L390〕 | float 〔L392〕 | 必填 · number 〔chat-completion-token-logprob〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs.content.token` | string 〔L389〕 | string 〔L391〕 | 必填 · string 〔chat-completion-token-logprob〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs.content.top_logprobs` | 未在本节索引定位 | 未在本节索引定位 | 必填 · array 〔chat-completion-token-logprob〕<br>元素 · object 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.content.top_logprobs.bytes` | 未在本节索引定位 | 未在本节索引定位 | 必填 · array · nullable=true 〔chat-completion-token-logprob〕<br>元素 · integer 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.content.top_logprobs.logprob` | 未在本节索引定位 | 未在本节索引定位 | 必填 · number 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.content.top_logprobs.token` | 未在本节索引定位 | 未在本节索引定位 | 必填 · string 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content` | 未在本节索引定位 | 未在本节索引定位 | 元素 · object 〔chat-completion-token-logprob〕<br>可选 · array · nullable=true 〔create-chat-completion-stream-response〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.bytes` | 未在本节索引定位 | 未在本节索引定位 | 必填 · array · nullable=true 〔chat-completion-token-logprob〕<br>元素 · integer 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.logprob` | 未在本节索引定位 | 未在本节索引定位 | 必填 · number 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.token` | 未在本节索引定位 | 未在本节索引定位 | 必填 · string 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.top_logprobs` | 未在本节索引定位 | 未在本节索引定位 | 必填 · array 〔chat-completion-token-logprob〕<br>元素 · object 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.top_logprobs.bytes` | 未在本节索引定位 | 未在本节索引定位 | 必填 · array · nullable=true 〔chat-completion-token-logprob〕<br>元素 · integer 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.top_logprobs.logprob` | 未在本节索引定位 | 未在本节索引定位 | 必填 · number 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.logprobs.reasoning_content.top_logprobs.token` | 未在本节索引定位 | 未在本节索引定位 | 必填 · string 〔chat-completion-token-logprob〕 | 已有字段定义：DeepSeek Chat |
| `choices.server_tool_event` | 未在本节索引定位 | 未在本节索引定位 | 可选 · object 〔create-chat-completion-stream-response〕 | 已有字段定义：DeepSeek Chat |
| `created` | integer 〔L365〕 | integer 〔L367〕 | 必填 · integer 〔create-chat-completion-stream-response〕 | 逐列核对类型、分支与约束 |
| `first_token_return_time` | float 〔L401〕 | float 〔L403〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `id` | string 〔L366〕 | string 〔L368〕 | 必填 · string 〔create-chat-completion-stream-response〕 | 逐列核对类型、分支与约束 |
| `model` | string 〔L367〕 | string 〔L369〕 | 必填 · string 〔create-chat-completion-stream-response〕 | 逐列核对类型、分支与约束 |
| `object` | string 〔L368〕 | string 〔L370〕 | 必填 · string · 枚举 ["chat.completion.chunk"] 〔create-chat-completion-stream-response〕 | 逐列核对类型、分支与约束 |
| `service_tier` | string 〔L400〕 | string 〔L402〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `system_fingerprint` | 未在本节索引定位 | 未在本节索引定位 | 必填 · string 〔create-chat-completion-stream-response〕 | 已有字段定义：DeepSeek Chat |
| `usage` | object 〔L392〕 | object 〔L394〕 | 末块为 object；此前依 include_usage 为 null 或省略 〔D api:118、824–828〕 | 按帧阶段读取 |
| `usage.completion_tokens` | integer 〔L393〕 | integer 〔L395〕 | integer（示例 11） 〔D api:118、824–828〕 | 按帧阶段读取 |
| `usage.completion_tokens_details` | object 〔L396〕 | object 〔L398〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `usage.completion_tokens_details.reasoning_tokens` | integer 〔L397〕 | integer 〔L399〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `usage.prompt_tokens` | integer 〔L394〕 | integer 〔L396〕 | integer（示例 7） 〔D api:118、824–828〕 | 按帧阶段读取 |
| `usage.prompt_tokens_details` | object 〔L398〕 | object 〔L400〕 | object 〔D api:118、824–828〕 | 按帧阶段读取 |
| `usage.prompt_tokens_details.cached_tokens` | integer 〔L399〕 | integer 〔L401〕 | integer（示例 0） 〔D api:118、824–828〕 | 按帧阶段读取 |
| `usage.prompt_cache_hit_tokens` | 未在本节索引定位 | 未在本节索引定位 | integer（示例 0） 〔D api:118〕 | DeepSeek 官方末块示例。 |
| `usage.prompt_cache_miss_tokens` | 未在本节索引定位 | 未在本节索引定位 | integer（示例 7） 〔D api:118〕 | DeepSeek 官方末块示例。 |
| `usage.total_tokens` | integer 〔L395〕 | integer 〔L397〕 | integer（示例 18） 〔D api:118、824–828〕 | 按帧阶段读取 |

## 证据来源

华为 H0、H1、H2、H3 对应下列官方 HTML。原登记 Markdown 本次返回 HTTP 403；HTML 证据为单独核对。L 为本次网页阅读行号，网页改版时可按章节与字段名定位。智谱 Z 与 DeepSeek D/G 的行号和 schema 名对应下列批次正文。

- H0 [华为 MaaS Chat V2 官方字段表](https://support.huaweicloud.com/model-call-maas/model-call-019.html)

- H1 [华为 OpenAI 兼容 Chat 官方字段表](https://support.huaweicloud.com/model-call-maas/model-call-021.html)

- [deepseek.chat.reference](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion.md) · `deepseek/chat/api.md` · SHA-256 `7f5c7b1bb0aa20506e6cdae5e9741f0250e9248910737716a4786415daa619fc`

- [deepseek.chat.thinking_mode](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode.md) · `deepseek/common/thinking-mode.md` · SHA-256 `c2e5684064d385674cf1830f1007b3cc9172b2043307f88c7bcdb89e80440498`

- [deepseek.chat.tool_calls](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md) · `deepseek/common/tool-calls.md` · SHA-256 `046c2f53a0c8536f8f121b54e5a1ad8df4d92f359edf0765e9fbfbb75ee2181e`
