# 华为与智谱 · Chat

文档对比日期为 2026-12-11。输入批次结束时间为 2026-12-11T04:02:57.163501+00:00。适用模型以各端官方页面为准。历史实测记录未随批次提供，用例状态均为待执行。

## 会影响接入的差异

| 字段或行为 | 华为 MaaS Chat V2 | 华为 OpenAI 兼容 Chat | 智谱 Chat | 差异与待测点 |
|---|---|---|---|---|
| 路由与模型 | POST /v2/chat/completions | POST /openai/v1/chat/completions | 服务根 /api/ 下 POST /paas/v4/chat/completions | 记录 base URL、路径和响应模型。华为两个路径分别发基线。H0/H1 L129；Z OpenAPI paths/servers。 |
| 采样范围 | temperature 0–2，top_p 0–1 | 同前 | 语言模型 temperature 0–1，top_p 0.01–1，都限两位小数；do_sample=false 时两者被忽略 | 固定 GLM 型号与思考开关，分别提交 temperature=1、1.01、0.555 和 top_p=0、0.01、0.555。2xx 只能确认接受。H0 L235–244；H1 L233–242；Z L451–493。 |
| 推理开关 | thinking.type 枚举 enabled/disabled | chat_template_kwargs.thinking 布尔 | thinking.type；GLM-5.4、5.3 的 effort 支持 low/high/max；GLM-5.2 另有别名 | 同一适用模型逐端切换，不把两个华为请求体原样复用。查 reasoning_content 和 usage，并记录空值。H0 L210–214、267–286，H1 L199–203、269–288，Z L434–450。 |
| 续写 | 最后 assistant 的 prefix=true | continue_final_message=true 配合 add_generation_prompt=false；二者同 true 文档规定报错 | Z 语言模型 assistant 消息结构未列相同开关 | 指定独特前缀和固定短后缀，记录原始输出及是否重复前缀。H0 L201–205；H1 L224–232；Z ChatCompletionLanguageRequest。 |
| 长度 | GLM-5.4 和 5.3 两个上限字段同时指定时 max_completion_tokens 优先；其他模型依文档分支 | 同前 | 语言模型支持 max_tokens；若干 GLM 系列标 128K 上限。语音分支 GLM-4-Voice 最大 4096，默认 1024 | 比较同型号和短上限，区分思考与正文消耗。华为 64K 等默认值不可写成最大值。H0 L215–234；H1 L204–223；Z L494–507、691–698。 |
| 工具策略 | 可选 none/auto/required 或指定函数，需按模型核实 | 同前 | 语言模型 function 的 tool_choice 仅列 auto，tools 列函数、检索、搜索、MCP 等；tool_stream 有模型白名单 | 统一提供本地无副作用函数，再改 auto→required→命名函数。记录拒绝、调用 ID、参数字符串、片段拼接和回填结果。H0 L291–320；H1 L293–322；Z L507–535。 |
| 用量尾块 | include_usage 默认 true，声明无法关闭；额外尾块 choices=[]；GLM-5.4 支持 chunk_include_usage 累计 | include_usage 一处写不能关闭，一处列 false 会关闭，保留文档冲突 | chunk_include_usage 省略/false 仅末块，true 为逐块累计并受模型限制；各块不能相加 | 省略、false、true 分开测，保留原始 SSE，分别记 choices 长度、usage 缺失/null/对象、[DONE]。H0 L260–265、287–290；H1 L259–267、289–292；Z L411–434。 |

智谱另有音频请求 oneOf 分支。仅适用音频模型的字段须标明分支，不能覆盖语言模型的同名字段。Z L98–108、575–719。智谱响应还列 sensitive、network_error 和 model_context_window_exceeded 等 finish_reason，要区分 HTTP 层失败与 200 响应中的结束原因。Z L747–751、917–930。

## 实测交接

用原始 HTTP 在每个接口分别建立正控。最小请求为 `{"model":"<本端可用模型>","messages":[{"role":"user","content":"只回复 OK"}],"stream":false}`。使用双方可用的相同模型版本时记下部署，无法对齐时按各自模型报告。

| 用例 ID | 场景 | 操作与判据 |
|---|---|---|
| ZC-ROUTE | 路由与模型 | 记录 base URL、路径和响应模型。华为两个路径分别发基线。H0/H1 L129；Z OpenAPI paths/servers。 |
| ZC-SAMPLING | 采样范围 | 固定 GLM 型号与思考开关，分别提交 temperature=1、1.01、0.555 和 top_p=0、0.01、0.555。2xx 只能确认接受。H0 L235–244；H1 L233–242；Z L451–493。 |
| ZC-THINK | 推理开关 | 同一适用模型逐端切换，不把两个华为请求体原样复用。查 reasoning_content 和 usage，并记录空值。H0 L210–214、267–286，H1 L199–203、269–288，Z L434–450。 |
| ZC-PREFIX | 续写 | 指定独特前缀和固定短后缀，记录原始输出及是否重复前缀。H0 L201–205；H1 L224–232；Z ChatCompletionLanguageRequest。 |
| ZC-TOKENS | 长度 | 比较同型号和短上限，区分思考与正文消耗。华为 64K 等默认值不可写成最大值。H0 L215–234；H1 L204–223；Z L494–507、691–698。 |
| ZC-TOOLS | 工具策略 | 统一提供本地无副作用函数，再改 auto→required→命名函数。记录拒绝、调用 ID、参数字符串、片段拼接和回填结果。H0 L291–320；H1 L293–322；Z L507–535。 |
| ZC-USAGE | 用量尾块 | 省略、false、true 分开测，保留原始 SSE，分别记 choices 长度、usage 缺失/null/对象、[DONE]。H0 L260–265、287–290；H1 L259–267、289–292；Z L411–434。 |

每次记录用例 ID、来源批次、厂商、接口和区域、实际请求/响应模型、SDK 或原始 HTTP、思考与工具模式、时间、脱敏请求、响应或 SSE 原帧。区分拒绝、接受但效果未判定、可观察效果。关联历史记录时附原用例与原始证据位置；缺关键条件时标为待复现。

ZC-TOOLS 复现条件：智谱在支持 `tool_stream` 的型号（如 GLM-5.3）设置 `stream=true`、`tool_stream=true`，固定一个无副作用函数。按 `choices[].index` 和 `delta.tool_calls[].index` 分组拼接 `function.arguments`，完整后解析 JSON；回传 assistant 工具调用，再用 `role=tool` 与对应 `tool_call_id` 送回结果。无调用时记为未覆盖。ZC-USAGE 单独变更 `stream_options.chunk_include_usage`；正常结束取末值，中断缺最终用量记未知。H0/H1 的逐块累计只列 GLM-5.4。证据见 Z L350–410、426–434、506–514、891–937 与 H0/H1 的 `stream_options.chunk_include_usage`。智谱[工具流式输出指南](https://docs.bigmodel.cn/cn/guide/capabilities/stream-tool)（2026-12-11 核读）演示按工具索引追加参数片段。

## 逐字段索引

同一字段在请求、同步响应、流式响应中分别列出。路径用点号连接，数组元素沿用字段名；联合类型以单元格里的 schema 名或华为原表行号定位分支。“必填”指所在对象分支。索引只列结构化定义，描述中的生效条件及文档冲突见前两节。“未在本节索引定位”需回查正文或指南。

### 请求

| 字段或行为 | 华为 MaaS Chat V2 | 华为 OpenAI 兼容 Chat | 智谱 Chat | 差异与待测点 |
|---|---|---|---|---|
| `add_generation_prompt` | 未在本节索引定位 | boolean · 可选 〔L229〕 | 未在本节索引定位 | 已有字段定义：华为 OpenAI 兼容 Chat |
| `chat_template_kwargs` | 未在本节索引定位 | object · 可选 〔L199〕 | 未在本节索引定位 | 已有字段定义：华为 OpenAI 兼容 Chat |
| `chat_template_kwargs.thinking` | 未在本节索引定位 | boolean · 可选 〔L200〕 | 未在本节索引定位 | 已有字段定义：华为 OpenAI 兼容 Chat |
| `continue_final_message` | 未在本节索引定位 | boolean · 可选 〔L224〕 | 未在本节索引定位 | 已有字段定义：华为 OpenAI 兼容 Chat |
| `do_sample` | 未在本节索引定位 | 未在本节索引定位 | boolean · 默认 true 〔ChatCompletionLanguageRequest, ChatCompletionAudioRequest〕 | 已有字段定义：智谱 Chat |
| `frequency_penalty` | number/null · 可选 · [-2,2]；DeepSeek-V4.1-Flash-1017、GLM-5.4 不支持，openPangu-2.1-Pro 固定为 0 〔L250〕 | number/null · 可选 · [-2,2]；DeepSeek-V4.1-Flash-1017、GLM-5.4 不支持，openPangu-2.1-Pro 固定为 0 〔L244〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `logprobs` | boolean/null · 可选，默认 false；GLM-5.4 不支持 〔L246〕 | boolean/null · 可选，默认 false；GLM-5.4 不支持 〔L254〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `max_completion_tokens` | integer/null · 可选 〔L215〕 | integer/null · 可选 〔L204〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `max_tokens` | integer/null · 可选 〔L225〕 | integer/null · 可选 〔L214〕 | integer · ≥ 1 · ≤ 131072 〔ChatCompletionLanguageRequest〕<br>integer · ≥ 1 · ≤ 4096 〔ChatCompletionAudioRequest〕 | 逐列核对类型、分支与约束 |
| `messages` | object[] · 必填 〔L151〕 | object[] · 必填 〔L151〕 | array · 最少项 1 · 必填 〔ChatCompletionLanguageRequest, ChatCompletionAudioRequest〕<br>元素 · object 〔ChatCompletionLanguageRequest / 用户消息, ChatCompletionLanguageRequest / 系统消息, ChatCompletionLanguageRequest / 助手消息, ChatCompletionLanguageRequest / 工具消息, ChatCompletionAudioRequest / 用户消息, ChatCompletionAudioRequest / 系统消息, ChatCompletionAudioRequest / 助手消息〕 | 逐列核对类型、分支与约束 |
| `messages.audio` | 未在本节索引定位 | 未在本节索引定位 | object 〔ChatCompletionAudioRequest / 助手消息〕 | 已有字段定义：智谱 Chat |
| `messages.audio.id` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionAudioRequest / 助手消息〕 | 已有字段定义：智谱 Chat |
| `messages.content` | string/object[] · 必填 〔L153, L157, L193, L209〕 | string/object[] · 必填 〔L153, L185, L189, L198〕 | array · 必填 〔ChatCompletionLanguageRequest / 用户消息, ChatCompletionAudioRequest / 用户消息〕<br>元素 · object 〔VisionMultimodalContentItem / 文本, VisionMultimodalContentItem / 图片, VisionMultimodalContentItem / 视频, VisionMultimodalContentItem / 文件, AudioMultimodalContentItem / 文本, AudioMultimodalContentItem / 音频〕<br>string · 必填 〔ChatCompletionLanguageRequest / 用户消息, ChatCompletionLanguageRequest / 系统消息, ChatCompletionLanguageRequest / 工具消息, ChatCompletionAudioRequest / 用户消息, ChatCompletionAudioRequest / 系统消息〕<br>string 〔ChatCompletionLanguageRequest / 助手消息, ChatCompletionAudioRequest / 助手消息〕 | 逐列核对类型、分支与约束 |
| `messages.content.file` | 未在本节索引定位 | 未在本节索引定位 | object · 必填 〔VisionMultimodalContentItem / 文件〕 | 已有字段定义：智谱 Chat |
| `messages.content.file.file_data` | 未在本节索引定位 | 未在本节索引定位 | string 〔VisionMultimodalContentItem / 文件〕 | 已有字段定义：智谱 Chat |
| `messages.content.file.file_id` | 未在本节索引定位 | 未在本节索引定位 | string 〔VisionMultimodalContentItem / 文件〕 | 已有字段定义：智谱 Chat |
| `messages.content.file.file_url` | 未在本节索引定位 | 未在本节索引定位 | string 〔VisionMultimodalContentItem / 文件〕 | 已有字段定义：智谱 Chat |
| `messages.content.file.filename` | 未在本节索引定位 | 未在本节索引定位 | string 〔VisionMultimodalContentItem / 文件〕 | 已有字段定义：智谱 Chat |
| `messages.content.image_url` | object · content.type=image_url 时必填 〔L163〕 | object · content.type=image_url 时必填 〔L156〕 | object · 必填 〔VisionMultimodalContentItem / 图片〕 | 逐列核对类型、分支与约束 |
| `messages.content.image_url.url` | string · 可选 〔L168〕 | string · 可选 〔L160〕 | string · 必填 〔VisionMultimodalContentItem / 图片〕 | 逐列核对类型、分支与约束 |
| `messages.content.input_audio` | 未在本节索引定位 | 未在本节索引定位 | object · 必填 〔AudioMultimodalContentItem / 音频〕 | 已有字段定义：智谱 Chat |
| `messages.content.input_audio.data` | 未在本节索引定位 | 未在本节索引定位 | string · 必填 〔AudioMultimodalContentItem / 音频〕 | 已有字段定义：智谱 Chat |
| `messages.content.input_audio.format` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["wav","mp3"] · 必填 〔AudioMultimodalContentItem / 音频〕 | 已有字段定义：智谱 Chat |
| `messages.content.text` | string · 必填 〔L155, L162〕 | string · 必填 〔L155, L187〕 | string · 必填 〔VisionMultimodalContentItem / 文本, AudioMultimodalContentItem / 文本〕 | 逐列核对类型、分支与约束 |
| `messages.content.type` | string · 必填 〔L154, L158〕 | string · 必填 〔L154, L186〕 | string · 枚举 ["text"] · 默认 text · 必填 〔VisionMultimodalContentItem / 文本, AudioMultimodalContentItem / 文本〕<br>string · 枚举 ["image_url"] · 默认 image_url · 必填 〔VisionMultimodalContentItem / 图片〕<br>string · 枚举 ["video_url"] · 默认 video_url · 必填 〔VisionMultimodalContentItem / 视频〕<br>string · 枚举 ["file"] · 默认 file · 必填 〔VisionMultimodalContentItem / 文件〕<br>string · 枚举 ["input_audio"] · 默认 input_audio · 必填 〔AudioMultimodalContentItem / 音频〕 | 逐列核对类型、分支与约束 |
| `messages.content.video_url` | 未在本节索引定位 | 未在本节索引定位 | object · 必填 〔VisionMultimodalContentItem / 视频〕 | 已有字段定义：智谱 Chat |
| `messages.content.video_url.url` | 未在本节索引定位 | 未在本节索引定位 | string · 必填 〔VisionMultimodalContentItem / 视频〕 | 已有字段定义：智谱 Chat |
| `messages.prefix` | boolean · 可选 〔L201〕 | 未在本节索引定位 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2 |
| `messages.reasoning_content` | string · 可选 〔L194〕 | 未在本节索引定位 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2 |
| `messages.role` | string · 必填 〔L152, L156, L192, L207〕 | string · 必填 〔L152, L184, L188, L196〕 | string · 枚举 ["user"] · 默认 user · 必填 〔ChatCompletionLanguageRequest / 用户消息, ChatCompletionAudioRequest / 用户消息〕<br>string · 枚举 ["system"] · 默认 system · 必填 〔ChatCompletionLanguageRequest / 系统消息, ChatCompletionAudioRequest / 系统消息〕<br>string · 枚举 ["assistant"] · 默认 assistant · 必填 〔ChatCompletionLanguageRequest / 助手消息, ChatCompletionAudioRequest / 助手消息〕<br>string · 枚举 ["tool"] · 默认 tool · 必填 〔ChatCompletionLanguageRequest / 工具消息〕 | 逐列核对类型、分支与约束 |
| `messages.tool_call_id` | string · role=tool 时必填 〔L208〕 | string · role=tool 时必填 〔L197〕 | string 〔ChatCompletionLanguageRequest / 工具消息〕 | 逐列核对类型、分支与约束 |
| `messages.tool_calls` | array · 可选 〔L195〕 | array · role=tool 时必填 〔L190〕 | array 〔ChatCompletionLanguageRequest / 助手消息〕<br>元素 · object 〔ChatCompletionLanguageRequest / 助手消息〕 | 逐列核对类型、分支与约束 |
| `messages.tool_calls.function` | object · 必填 〔L198〕 | object · 必填 〔L193〕 | object 〔ChatCompletionLanguageRequest / 助手消息〕 | 逐列核对类型、分支与约束 |
| `messages.tool_calls.function.arguments` | string · 必填 〔L199〕 | string · role=tool 时必填 〔L194〕 | string · 必填 〔ChatCompletionLanguageRequest / 助手消息〕 | 逐列核对类型、分支与约束 |
| `messages.tool_calls.function.name` | string · 必填 〔L200〕 | string · role=tool 时必填 〔L195〕 | string · 必填 〔ChatCompletionLanguageRequest / 助手消息〕 | 逐列核对类型、分支与约束 |
| `messages.tool_calls.id` | string · role=tool 时必填 〔L196〕 | string · role=tool 时必填 〔L191〕 | string · 必填 〔ChatCompletionLanguageRequest / 助手消息〕 | 逐列核对类型、分支与约束 |
| `messages.tool_calls.type` | string · 必填 〔L197〕 | string · role=tool 时必填 〔L192〕 | string · 枚举 ["function","web_search","retrieval"] · 必填 〔ChatCompletionLanguageRequest / 助手消息〕 | 逐列核对类型、分支与约束 |
| `model` | string · 必填 〔L150〕 | string · 必填 〔L150〕 | string · 枚举 ["glm-5.4","glm-5.3","glm-5.3-flashx","glm-5.3-flashx-legal","glm-5.3-flash","glm-5.2","glm-5.1","glm-5-turbo","glm-5","glm-5v-turbo","glm-4.7","glm-4.7-flash","glm-4.7-flashx","glm-4.6","glm-4.6v","glm-4.6v-flash","glm-4.6v-flashx","glm-4.5-air","glm-4.5-airx","glm-4.5-flash","glm-4.1v-thinking-flashx","glm-4.1v-thinking-flash","glm-4v-flash","glm-4-flash-250414","glm-4-flashx-250414","autoglm-phone"] · 默认 glm-5.4 · 必填 〔ChatCompletionLanguageRequest〕<br>string · 枚举 ["glm-4-voice","禁用仅占位"] · 默认 glm-4-voice · 必填 〔ChatCompletionAudioRequest〕 | 逐列核对类型、分支与约束 |
| `presence_penalty` | number/null · 可选 · [-2,2]；DeepSeek-V4.1-Flash-1017、GLM-5.4 不支持，openPangu-2.1-Pro 固定为 0 〔L255〕 | number/null · 可选 · [-2,2]；DeepSeek-V4.1-Flash-1017、GLM-5.4 不支持，openPangu-2.1-Pro 固定为 0 〔L249〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `reasoning_effort` | string · 可选 〔L267〕 | string · 可选 〔L269〕 | string · 枚举 ["max","xhigh","high","medium","low","minimal","none"] · 默认 max 〔ChatCompletionLanguageRequest〕 | 逐列核对类型、分支与约束 |
| `request_id` | 未在本节索引定位 | 未在本节索引定位 | string · 最短 6 · 最长 64 〔ChatCompletionLanguageRequest, ChatCompletionAudioRequest〕 | 已有字段定义：智谱 Chat |
| `response_format` | 未在本节索引定位 | 未在本节索引定位 | object 〔ChatCompletionLanguageRequest〕 | 已有字段定义：智谱 Chat |
| `response_format.type` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["text","json_object"] · 默认 text · 必填 〔ChatCompletionLanguageRequest〕 | 已有字段定义：智谱 Chat |
| `stop` | string/string[]/null · 可选 〔L266〕 | string / string[] / null · 可选 〔L268〕 | array · 最多项 4 〔ChatCompletionLanguageRequest, ChatCompletionAudioRequest〕<br>元素 · string 〔ChatCompletionLanguageRequest, ChatCompletionAudioRequest〕 | 逐列核对类型、分支与约束 |
| `stream` | boolean/null · 可选 〔L260〕 | boolean/null · 可选 〔L259〕 | boolean · 默认 false 〔ChatCompletionLanguageRequest, ChatCompletionAudioRequest〕 | 逐列核对类型、分支与约束 |
| `stream_options` | object/null · 可选 〔L264〕 | object/null · 可选 〔L263〕 | object 〔ChatCompletionLanguageRequest〕 | 逐列核对类型、分支与约束 |
| `stream_options.chunk_include_usage` | boolean · 默认 false，仅 GLM-5.4 支持逐块累计 〔H0 L287–290〕 | boolean · 默认 false，仅 GLM-5.4 支持逐块累计 〔H1 L289–292〕 | boolean · 默认 false 〔ChatCompletionLanguageRequest〕 | 逐列核对类型、分支与约束 |
| `stream_options.include_usage` | boolean · 可选 〔L265〕 | boolean · 可选 〔L264〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `temperature` | float/null · 可选 · [0,2] 〔L235〕 | float/null · 可选 · [0,2] 〔L233〕 | number · [0,1]，限两位小数；schema 默认 1，正文按模型区分：GLM-5.4/5.3 等为 1，GLM-4.5 系列为 0.6，GLM-4 系列为 0.75，所列视觉系列为 0.8，AutoGLM-Phone 为 0 〔Z L462–477〕<br>number · 默认 0.8 · ≥ 0 · ≤ 1 〔ChatCompletionAudioRequest〕 | 逐列核对类型、分支与约束 |
| `thinking` | object · 可选 〔L210〕 | 未在本节索引定位 | object 〔ChatThinking〕 | 已有字段定义：华为 MaaS Chat V2、智谱 Chat |
| `thinking.clear_thinking` | 未在本节索引定位 | 未在本节索引定位 | boolean · 默认 true 〔ChatThinking〕 | 已有字段定义：智谱 Chat |
| `thinking.type` | string · 必填 〔L211〕 | 未在本节索引定位 | string · 枚举 ["enabled","disabled"] · 默认 enabled 〔ChatThinking〕 | 已有字段定义：华为 MaaS Chat V2、智谱 Chat |
| `tool_choice` | string/object · 可选 〔L309〕 | string/object · 可选 〔L311〕 | string · 枚举 ["auto"] 〔ChatCompletionLanguageRequest〕 | 逐列核对类型、分支与约束 |
| `tool_choice.function` | object · 必填 〔L319〕 | object · 必填 〔L321〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `tool_choice.function.name` | string · 必填 〔L320〕 | string · 必填 〔L322〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `tool_choice.type` | string · 必填 〔L318〕 | string · 必填 〔L320〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `tool_stream` | 未在本节索引定位 | 未在本节索引定位 | boolean · 默认 false 〔ChatCompletionLanguageRequest〕 | 已有字段定义：智谱 Chat |
| `tools` | object[]/null · 可选 〔L291〕 | object[]/null · 可选 〔L293〕 | array 〔ChatCompletionLanguageRequest〕<br>元素 · object 〔FunctionToolSchema, RetrievalToolSchema, WebSearchToolSchema, MCPToolSchema〕 | 逐列核对类型、分支与约束 |
| `tools.function` | object · 必填 〔L293〕 | object · 必填 〔L295〕 | object · 必填 〔FunctionObject〕 | 逐列核对类型、分支与约束 |
| `tools.function.description` | string · 可选 〔L295〕 | string · 可选 〔L297〕 | string · 必填 〔FunctionObject〕 | 逐列核对类型、分支与约束 |
| `tools.function.name` | string · 必填 〔L294〕 | string · 必填 〔L296〕 | string · 最短 1 · 最长 64 · 必填 〔FunctionObject〕 | 逐列核对类型、分支与约束 |
| `tools.function.parameters` | object · 可选 〔L296〕 | object · 可选 〔L298〕 | object · 必填 〔FunctionParameters〕 | 逐列核对类型、分支与约束 |
| `tools.mcp` | 未在本节索引定位 | 未在本节索引定位 | object · 必填 〔MCPObject〕 | 已有字段定义：智谱 Chat |
| `tools.mcp.allowed_tools` | 未在本节索引定位 | 未在本节索引定位 | array 〔MCPObject〕<br>元素 · string 〔MCPObject〕 | 已有字段定义：智谱 Chat |
| `tools.mcp.headers` | 未在本节索引定位 | 未在本节索引定位 | object 〔MCPObject〕 | 已有字段定义：智谱 Chat |
| `tools.mcp.server_label` | 未在本节索引定位 | 未在本节索引定位 | string · 必填 〔MCPObject〕 | 已有字段定义：智谱 Chat |
| `tools.mcp.server_url` | 未在本节索引定位 | 未在本节索引定位 | string 〔MCPObject〕 | 已有字段定义：智谱 Chat |
| `tools.mcp.transport_type` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["sse","streamable-http"] · 默认 streamable-http 〔MCPObject〕 | 已有字段定义：智谱 Chat |
| `tools.retrieval` | 未在本节索引定位 | 未在本节索引定位 | object · 必填 〔RetrievalObject〕 | 已有字段定义：智谱 Chat |
| `tools.retrieval.knowledge_id` | 未在本节索引定位 | 未在本节索引定位 | string · 必填 〔RetrievalObject〕 | 已有字段定义：智谱 Chat |
| `tools.retrieval.prompt_template` | 未在本节索引定位 | 未在本节索引定位 | string 〔RetrievalObject〕 | 已有字段定义：智谱 Chat |
| `tools.type` | string · 必填 〔L292〕 | string · 必填 〔L294〕 | string · 枚举 ["function"] · 默认 function · 必填 〔FunctionToolSchema〕<br>string · 枚举 ["retrieval"] · 默认 retrieval · 必填 〔RetrievalToolSchema〕<br>string · 枚举 ["web_search"] · 默认 web_search · 必填 〔WebSearchToolSchema〕<br>string · 枚举 ["mcp"] · 默认 mcp · 必填 〔MCPToolSchema〕 | 逐列核对类型、分支与约束 |
| `tools.web_search` | 未在本节索引定位 | 未在本节索引定位 | object · 必填 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.content_size` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["medium","high"] 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.count` | 未在本节索引定位 | 未在本节索引定位 | integer · ≥ 1 · ≤ 50 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.enable` | 未在本节索引定位 | 未在本节索引定位 | boolean 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.require_search` | 未在本节索引定位 | 未在本节索引定位 | boolean 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.result_sequence` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["before","after"] 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.search_domain_filter` | 未在本节索引定位 | 未在本节索引定位 | string 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.search_engine` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["search_std","search_pro","search_pro_sogou","search_pro_quark"] · 必填 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.search_intent` | 未在本节索引定位 | 未在本节索引定位 | string 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.search_prompt` | 未在本节索引定位 | 未在本节索引定位 | string 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.search_query` | 未在本节索引定位 | 未在本节索引定位 | string 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.search_recency_filter` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["oneDay","oneWeek","oneMonth","oneYear","noLimit"] 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `tools.web_search.search_result` | 未在本节索引定位 | 未在本节索引定位 | boolean 〔WebSearchObject〕 | 已有字段定义：智谱 Chat |
| `top_k` | integer · 1–2147483647 · GLM-5.4 不支持；未列默认值 〔L245〕 | integer · 1–2147483647 · GLM-5.4 不支持；默认 20 〔L243〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `top_p` | float/null · 可选 · [0,1] 〔L241〕 | float/null · 可选 · [0,1] 〔L239〕 | number · [0.01,1]，限两位小数；schema 默认 0.95，正文另列 GLM-4 系列 0.9、所列视觉系列 0.6、AutoGLM-Phone 0.85 〔Z L478–493〕<br>number · 默认 0.6 · ≥ 0.01 · ≤ 1 〔ChatCompletionAudioRequest〕 | 逐列核对类型、分支与约束 |
| `user_id` | 未在本节索引定位 | 未在本节索引定位 | string · 最短 6 · 最长 128 〔ChatCompletionLanguageRequest, ChatCompletionAudioRequest〕 | 已有字段定义：智谱 Chat |
| `watermark_enabled` | 未在本节索引定位 | 未在本节索引定位 | boolean 〔ChatCompletionAudioRequest〕 | 已有字段定义：智谱 Chat |

### 响应

| 字段或行为 | 华为 MaaS Chat V2 | 华为 OpenAI 兼容 Chat | 智谱 Chat | 差异与待测点 |
|---|---|---|---|---|
| `choices` | object[] 〔L329〕 | object[] 〔L331〕 | array 〔ChatCompletionResponse〕<br>元素 · object 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `choices.finish_reason` | string 〔L330〕 | string 〔L332〕 | string 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `choices.index` | integer 〔L334〕 | integer 〔L336〕 | integer 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs` | object/null 〔L347〕 | object/null 〔L349〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `choices.logprobs.content` | object[]/null 〔L348〕 | object[]/null 〔L350〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `choices.logprobs.content.bytes` | integer[]/null 〔L351〕 | integer[]/null 〔L353〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `choices.logprobs.content.logprob` | float 〔L350〕 | float 〔L352〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `choices.logprobs.content.token` | string 〔L349〕 | string 〔L351〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `choices.message` | object 〔L335〕 | object 〔L337〕 | object 〔ChatCompletionResponseMessage〕 | 逐列核对类型、分支与约束 |
| `choices.message.audio` | 未在本节索引定位 | 未在本节索引定位 | object 〔ChatCompletionResponseMessage〕 | 已有字段定义：智谱 Chat |
| `choices.message.audio.data` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessage〕 | 已有字段定义：智谱 Chat |
| `choices.message.audio.expires_at` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessage〕 | 已有字段定义：智谱 Chat |
| `choices.message.audio.id` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessage〕 | 已有字段定义：智谱 Chat |
| `choices.message.content` | string 〔L339〕 | string 〔L341〕 | string 〔ChatCompletionResponseMessage〕<br>array 〔ChatCompletionResponseMessage〕<br>元素 · object 〔ChatCompletionResponseMessage〕<br>string · 可为 null 〔ChatCompletionResponseMessage〕 | 逐列核对类型、分支与约束 |
| `choices.message.content.text` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessage〕 | 已有字段定义：智谱 Chat |
| `choices.message.content.type` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["text"] 〔ChatCompletionResponseMessage〕 | 已有字段定义：智谱 Chat |
| `choices.message.reasoning_content` | string/null 〔L340〕 | string/null 〔L342〕 | string 〔ChatCompletionResponseMessage〕 | 逐列核对类型、分支与约束 |
| `choices.message.role` | string 〔L336〕 | string 〔L338〕 | string 〔ChatCompletionResponseMessage〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls` | object[]/null 〔L341〕 | object[]/null 〔L343〕 | array 〔ChatCompletionResponseMessage〕<br>元素 · object 〔ChatCompletionResponseMessageToolCall〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls.function` | object 〔L344〕 | object 〔L346〕 | object 〔ChatCompletionResponseMessageToolCall〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls.function.arguments` | string 〔L346〕 | string 〔L348〕 | string · 必填 〔ChatCompletionResponseMessageToolCall〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls.function.name` | string 〔L345〕 | string 〔L347〕 | string · 必填 〔ChatCompletionResponseMessageToolCall〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls.id` | string 〔L342〕 | string 〔L344〕 | string 〔ChatCompletionResponseMessageToolCall〕 | 逐列核对类型、分支与约束 |
| `choices.message.tool_calls.mcp` | 未在本节索引定位 | 未在本节索引定位 | object 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.arguments` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.error` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.id` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.name` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.output` | 未在本节索引定位 | 未在本节索引定位 | object 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.server_label` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.tools` | 未在本节索引定位 | 未在本节索引定位 | array 〔ChatCompletionResponseMessageToolCall〕<br>元素 · object 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.tools.annotations` | 未在本节索引定位 | 未在本节索引定位 | object 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.tools.description` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.tools.input_schema` | 未在本节索引定位 | 未在本节索引定位 | object 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.tools.input_schema.additionalProperties` | 未在本节索引定位 | 未在本节索引定位 | boolean 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.tools.input_schema.properties` | 未在本节索引定位 | 未在本节索引定位 | object 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.tools.input_schema.required` | 未在本节索引定位 | 未在本节索引定位 | array 〔ChatCompletionResponseMessageToolCall〕<br>元素 · string 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.tools.input_schema.type` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["object"] · 默认 object 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.tools.name` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.mcp.type` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["mcp_list_tools","mcp_call"] 〔ChatCompletionResponseMessageToolCall〕 | 已有字段定义：智谱 Chat |
| `choices.message.tool_calls.type` | string 〔L343〕 | string 〔L345〕 | string 〔ChatCompletionResponseMessageToolCall〕 | 逐列核对类型、分支与约束 |
| `content_filter` | 未在本节索引定位 | 未在本节索引定位 | array 〔ChatCompletionResponse〕<br>元素 · object 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `content_filter.level` | 未在本节索引定位 | 未在本节索引定位 | integer 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `content_filter.role` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `created` | integer 〔L325〕 | integer 〔L327〕 | integer 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `id` | string 〔L326〕 | string 〔L328〕 | string 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `model` | string 〔L327〕 | string 〔L329〕 | string 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `object` | string 〔L328〕 | string 〔L330〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `request_id` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `service_tier` | string 〔L360〕 | string 〔L362〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `usage` | object 〔L352〕 | object 〔L354〕 | object 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `usage.completion_tokens` | integer 〔L353〕 | integer 〔L355〕 | number 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `usage.completion_tokens_details` | object 〔L356〕 | object 〔L358〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `usage.completion_tokens_details.reasoning_tokens` | integer 〔L357〕 | integer 〔L359〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `usage.prompt_tokens` | integer 〔L354〕 | integer 〔L356〕 | number 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `usage.prompt_tokens_details` | object 〔L358〕 | object 〔L360〕 | object 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `usage.prompt_tokens_details.cached_tokens` | integer 〔L359〕 | integer 〔L361〕 | number 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `usage.total_tokens` | integer 〔L355〕 | integer 〔L357〕 | integer 〔ChatCompletionResponse〕 | 逐列核对类型、分支与约束 |
| `video_result` | 未在本节索引定位 | 未在本节索引定位 | array 〔ChatCompletionResponse〕<br>元素 · object 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `video_result.cover_image_url` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `video_result.url` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `web_search` | 未在本节索引定位 | 未在本节索引定位 | array 〔ChatCompletionResponse〕<br>元素 · object 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `web_search.content` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `web_search.icon` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `web_search.link` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `web_search.media` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `web_search.publish_date` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `web_search.refer` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |
| `web_search.title` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionResponse〕 | 已有字段定义：智谱 Chat |

### 流式

| 字段或行为 | 华为 MaaS Chat V2 | 华为 OpenAI 兼容 Chat | 智谱 Chat | 差异与待测点 |
|---|---|---|---|---|
| `choices` | object[] 〔L369〕 | object[] 〔L371〕 | array 〔ChatCompletionChunk〕<br>元素 · object 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta` | object 〔L375〕 | object 〔L377〕 | object 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.audio` | 未在本节索引定位 | 未在本节索引定位 | object 〔ChatCompletionChunk〕 | 已有字段定义：智谱 Chat |
| `choices.delta.audio.data` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionChunk〕 | 已有字段定义：智谱 Chat |
| `choices.delta.audio.expires_at` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionChunk〕 | 已有字段定义：智谱 Chat |
| `choices.delta.audio.id` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionChunk〕 | 已有字段定义：智谱 Chat |
| `choices.delta.content` | string 〔L379〕 | string 〔L381〕 | string 〔ChatCompletionChunk〕<br>array 〔ChatCompletionChunk〕<br>元素 · object 〔ChatCompletionChunk〕<br>string · 可为 null 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.content.text` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionChunk〕 | 已有字段定义：智谱 Chat |
| `choices.delta.content.type` | 未在本节索引定位 | 未在本节索引定位 | string · 枚举 ["text"] 〔ChatCompletionChunk〕 | 已有字段定义：智谱 Chat |
| `choices.delta.reasoning_content` | string/null 〔L380〕 | string/null 〔L382〕 | string 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.role` | string 〔L376〕 | string 〔L378〕 | string 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls` | object[]/null 〔L381〕 | object[]/null 〔L383〕 | array 〔ChatCompletionChunk〕<br>元素 · object 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls.function` | object 〔L384〕 | object 〔L386〕 | object 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls.function.arguments` | string 〔L386〕 | string 〔L388〕 | string 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls.function.name` | string 〔L385〕 | string 〔L387〕 | string 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls.id` | string 〔L382〕 | string 〔L384〕 | string 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.delta.tool_calls.index` | 未在本节索引定位 | 未在本节索引定位 | integer 〔ChatCompletionChunk〕 | 已有字段定义：智谱 Chat |
| `choices.delta.tool_calls.type` | string 〔L383〕 | string 〔L385〕 | string · 枚举 ["function"] 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.finish_reason` | string 〔L370〕 | string 〔L372〕 | string · schema 枚举 ["stop","length","tool_calls","sensitive","network_error"]；同一字段正文另列 model_context_window_exceeded，实返待测 〔Z L917–929〕 | 逐列核对类型、分支与约束 |
| `choices.index` | integer 〔L374〕 | integer 〔L376〕 | integer 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `choices.logprobs` | object/null 〔L387〕 | object/null 〔L389〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `choices.logprobs.content` | object[]/null 〔L388〕 | object[]/null 〔L390〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `choices.logprobs.content.bytes` | integer[]/null 〔L391〕 | integer[]/null 〔L393〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `choices.logprobs.content.logprob` | float 〔L390〕 | float 〔L392〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `choices.logprobs.content.token` | string 〔L389〕 | string 〔L391〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `content_filter` | 未在本节索引定位 | 未在本节索引定位 | array 〔ChatCompletionChunk〕<br>元素 · object 〔ChatCompletionChunk〕 | 已有字段定义：智谱 Chat |
| `content_filter.level` | 未在本节索引定位 | 未在本节索引定位 | integer 〔ChatCompletionChunk〕 | 已有字段定义：智谱 Chat |
| `content_filter.role` | 未在本节索引定位 | 未在本节索引定位 | string 〔ChatCompletionChunk〕 | 已有字段定义：智谱 Chat |
| `created` | integer 〔L365〕 | integer 〔L367〕 | integer 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `first_token_return_time` | float 〔L401〕 | float 〔L403〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `id` | string 〔L366〕 | string 〔L368〕 | string 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `model` | string 〔L367〕 | string 〔L369〕 | string 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `object` | string 〔L368〕 | string 〔L370〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `service_tier` | string 〔L400〕 | string 〔L402〕 | 未在本节索引定位 | 已有字段定义：华为 MaaS Chat V2、华为 OpenAI 兼容 Chat |
| `usage` | object 〔L392〕 | object 〔L394〕 | object · 可为 null 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `usage.completion_tokens` | integer 〔L393〕 | integer 〔L395〕 | integer 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `usage.completion_tokens_details` | object 〔L396〕 | object 〔L398〕 | object 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `usage.completion_tokens_details.reasoning_tokens` | integer 〔L397〕 | integer 〔L399〕 | integer 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `usage.prompt_tokens` | integer 〔L394〕 | integer 〔L396〕 | integer 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `usage.prompt_tokens_details` | object 〔L398〕 | object 〔L400〕 | object 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `usage.prompt_tokens_details.cached_tokens` | integer 〔L399〕 | integer 〔L401〕 | integer 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |
| `usage.total_tokens` | integer 〔L395〕 | integer 〔L397〕 | integer 〔ChatCompletionChunk〕 | 逐列核对类型、分支与约束 |

## 证据来源

华为 H0、H1、H2、H3 对应下列官方 HTML。原登记 Markdown 本次返回 HTTP 403；HTML 证据为单独核对。L 为本次网页阅读行号，网页改版时可按章节与字段名定位。智谱 Z 与 DeepSeek D/G 的行号和 schema 名对应下列批次正文。

- H0 [华为 MaaS Chat V2 官方字段表](https://support.huaweicloud.com/model-call-maas/model-call-019.html)

- H1 [华为 OpenAI 兼容 Chat 官方字段表](https://support.huaweicloud.com/model-call-maas/model-call-021.html)

- [zhipu.chat.compatibility-guide](https://docs.bigmodel.cn/cn/guide/develop/openai/introduction.md) · `zhipu/chat/compatibility-guide.md` · SHA-256 `dadeed40347680ad7dc6edc1ea664be2c53be2eb7e98df966c5968dd7698f0b5`

- [zhipu.chat.reference](https://docs.bigmodel.cn/api-reference/%E6%A8%A1%E5%9E%8B-api/%E5%AF%B9%E8%AF%9D%E8%A1%A5%E5%85%A8.md) · `zhipu/chat/reference.md` · SHA-256 `98314d82e5111aaa33d884fdd073a826ab40b56df392a5723764f4e18e03e08b`
