# 华为与DeepSeek · Anthropic Messages

文档对比日期为 2026-12-11。输入批次结束时间为 2026-12-11T04:02:57.163501+00:00。适用模型以各端官方页面为准。历史实测记录未随批次提供，用例状态均为待执行。

## 会影响接入的差异

采集日期为 2026-12-11。下文 H 表示[华为 MaaS Anthropic 兼容接口](https://support.huaweicloud.com/model-call-maas/model-call-022.html)，H 后数字是归档正文左列的网页行号。D 表示 [DeepSeek Messages API](https://api-docs.deepseek.com/zh-cn/api/create-message.md)，G 表示[兼容指南](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md)，D 和 G 后数字是本批 Markdown 行号。华为页的模型支持表随版本变化，验收以表中精确模型 ID 和地域为准。

| 字段或行为 | 华为 Anthropic Messages | DeepSeek Anthropic Messages | 差异与待测点 |
|---|---|---|---|
| HTTP 地址与凭据 | 西南-贵阳一；`https://api.modelarts-maas.com/anthropic/v1/messages`。接口表列 `x-api-key`，Python 示例用 Bearer。（H123–132、418–425） | `https://api.deepseek.com/anthropic/v1/messages`，也提供 `/anthropic/messages`。两种鉴权都支持，同时给出时 Bearer 优先。（D5–15） | 两端各测单一凭据。华为双头优先级未说明。 |
| `anthropic-version`、`anthropic-beta` | 本页接口表未列这两个头。 | version 忽略。引用已上传文件作为图片时须带 beta 值 `files-api-2025-04-14`。（D49–67） | 省略版本头的文本调用与文件图片调用是不同用例。 |
| `model` | 必填。按 H135–145 所示模型 ID，如 `deepseek-v4.1-flash-1017`。 | 必填。直连 `deepseek-flash`、`deepseek-v4-pro`，另有 Claude 别名映射。（D225–240；G60–70） | 比较协议行为时保留具体部署 ID；跨厂商模型名相似不构成同一权重或版本的证据。 |
| `messages`、`messages[].role` | 必填数组。字段表枚举 user、assistant；流式示例首条消息使用 system。（H153–158、426–432） | 至少一条消息；支持轮次间 system，但工具调用与其结果之间不得插入 system。（D241–250；G156–161） | 华为表与示例口径不同；首条和中途 system 分两次测。 |
| `system` | 可选字符串。（H152） | 字符串或系统文本块数组（D 的 AnthropicSystemContent、AnthropicSystemBlocks）。 | 固定系统指令，分别发字符串和仅一个文本块的数组。 |
| `messages[].content[].source`（image） | V4.1-Flash-1017 与 GLM-5.4 支持，来源为 url 或 base64；Flash-1017 最多 600 张，单边上限 8192 像素，达到 15 张时降为 4096 像素；GLM-5.4 只列 JPEG/JPG 和 PNG，最多 50 张，最大 6000×6000，单张上限原文为 5M。（H166–207） | Flash 支持 user 或工具结果中的图片；assistant 图片报 400。Pro 将图片替换为标志文本。接受 base64、URL、文件 ID，其中 file 需 beta 头。（G170；D header） | 用随机颜色的小图、相互颠倒的两张图，记录识别与错误；HTTP 成功不足以判定视觉输入已生效。 |
| `max_tokens` | HTTP 可选可空。GLM-5.3、5.4 和 V4.1-Flash-1017 计入思考与回答，其他模型仅限回答。V4.1-Flash-1017 默认 64K，其他模型有不同默认值。（H215–220） | HTTP 可选可空、最小 1，SDK 要求填写。包括思考输出，超模型上限会截到上限。特定 Claude Code/OpenCode 主 Agent 场景可上调有效限额。（D257–269；G93、109） | 各用原始 HTTP 测省略、null、0、1 和正常值。SDK 本地拦截单独记。 |
| `thinking.type` | enabled/disabled 随模型；GLM-5.3/5.4 表中只有 enabled，Flash-1017 两者都列，默认开启。（H210–214、368–384） | enabled 或 disabled，adaptive 映射为 enabled，budget_tokens 被忽略，显式 type 优先于 effort。（G102；D607–630） | 给两边各自的 Flash 单独测 adaptive，并记录返回思考块。 |
| 思考强度 | 顶层 `reasoning_effort`，枚举及别名因模型而异。Flash-1017 列 none/low/high/max，默认 high；GLM-5.3/5.4 默认 max。（H241–260） | `output_config.effort`；默认强度 high，minimal→low、medium/xhigh→high、ultra→max。显式 thinking.type 决定模式。（D635–657） | 客户端按接口映射字段路径。单次思考长度不能证明实际强度。 |
| `temperature` | [0,2]；Flash-1017 等默认 1，页内列其余模型的回退值。（H221–226） | [0,2]，默认 1；思考开启时固定 1，非思考时生效。（D323–335） | 相同范围中的“请求被接受”和“温度起效”需要不同证据。 |
| `top_p` | [0,1]，零包含在书面范围内；不同模型的默认值不同。（H227–234） | (0,1]。Flash 非思考时固定 1，思考时小于 0.95 的值按 0.95 处理；Pro 思考时依工具状态固定值。（D337–349；G105） | 精确测 0、接近 0、0.95、1、略大于 1；按模型及 thinking 区分报告。 |
| `stop_sequences[]` | 字符串数组，数量及单项字节上限未列。GLM-5.3/5.4 在思考与回答均生效，其他模型仅在回答生效。（H240） | 最多 16 个非空字符串，每项 UTF-8 最多 512 字节。（D307–321） | 数量 16/17、单项 512/513 字节、空字符串分别测，中文按字节计。 |
| `tools[].name`、`description` | name 必填、description 可选，名称约束未细列。（H261–264） | 客户端工具名称必填且唯一，1–128 位，由英数字、下划线和连字符组成，description 可选。（D1290–1315） | 用重复名、129 位名称和非 ASCII 名称做独立实验。 |
| `tools[].input_schema` | 字段表列可选，示例为 JSON 对象。（H264–276） | 客户端工具必填；schema 根 type 必须是 object。（D1290–1324） | 固定工具名，依次仅改省略 schema、空对象、数组根类型，区分省略与空值。 |
| `tool_choice` | 支持表按模型分列。GLM-5.4 仅 auto，Flash-1017 列 none、auto、required，openPangu-2.1-Pro 可指定函数。（H385–408） | none、auto、any、tool。思考模式下强制指定客户端工具返回 400；any 对客户端工具和服务端工具规则不同，disable_parallel_tool_use 忽略。（G135–142） | 华为“required”是支持表字样，其 HTTP 编码形状仍须确认；不能直接与 DeepSeek 的 any 同值互换。 |
| `messages[].content[].tool_use_id`、`tool_result.content` | tool_result 须有对应 ID，结果内容表列字符串。（H208–209） | 工具调用后须紧接 user，全部 ID 配对，结果块排在文本前。可用内容块数组，包含 tool_reference。请求恢复失败可回 400。（G144–154、179–182） | 用两次工具调用测试缺 ID、错 ID、顺序及块数组。按同一会话回传完整 assistant 内容。 |
| 延迟加载与请求扩展 | 此接口参考未列 defer_loading、tool_reference、metadata.user_id、safety_check、title、top_k。 | Flash 支持延迟加载；Pro 忽略加载效果。支持 metadata.user_id、safety_check.level、title.enabled；top_k、container、mcp_servers、service_tier 明确忽略。（G94–107、123；公共 tool-calls“延迟加载工具”） | 选择确定性检查，如 title 返回字段、加载前后可见工具。默认无输出变化不能自行推断忽略。 |
| 响应 `id/type/role/model/content` | 返回消息标识、message、assistant、模型和内容数组。列 text、thinking、tool_use、tool_result。（H281–296） | 核心字段必填；另外定义 server_tool_use、web_search_tool_result 等块。（D403–469 AnthropicMessage；G175–198） | 保留未知块的 type 和原始 JSON，工具调用时提取 id、name、input。 |
| 响应 `stop_reason`、`stop_sequence` | 非流式表把命中停止串归入 end_turn；流式 message_delta 却有 stop_sequence；两者都给命中串字段。（H297–301、353–360） | 命中时 stop_reason 为 stop_sequence，并返回命中串；枚举还列 refusal。（D307–309、449–469） | 仅当确定命中才比较，两种模式分别跑；华为文档自身有差异。 |
| `usage.input_tokens/output_tokens` 与缓存明细 | 给出输入、输出、缓存写入与命中、total_tokens；service_tier 标作 default。（H302–308） | cache_creation_input_tokens 当前恒为 0；输入总数需用普通输入与两类缓存计数相加；tier 枚举 standard。output_tokens_details 可含已计入的 thinking_tokens。（D809–875；G251–258） | 计费与统计需保留每个原始计数。不要把思考 token 或首帧用量重复加总。 |
| SSE 事件与终止 | 六种主事件，范例结尾先 message_stop，再发 [DONE]。（H313–319、486–489） | 同样有六种主事件；允许 ping/保活注释，明确无 [DONE]。message_stop 前断连属于不完整；可能有无名错误 data 帧。（D115–149；G251–257） | 终止以协议事件和连接状态判别。逐字节记录同一请求最后的命名事件、裸 data 帧和连接关闭。 |
| SSE `content_block_delta.delta.partial_json` | 工具参数增量以字符串返回，事件携带块 index。（H345–352） | 工具 JSON 分片按内容块拼接，在块结束后解析。（D115；AnthropicInputJsonDelta） | 对含引号、转义、中文的参数，按 index 独立拼接，只在块结束时解析一次。 |

## 实测交接

原始 HTTP 起点为 `{"model":"<该厂商模型>","messages":[{"role":"user","content":"只输出 OK"}],"max_tokens":32,"stream":false}`。两侧凭据取各自环境变量；保留请求体、实际模型、地域、HTTP 状态、脱敏错误体、返回时间、逐帧 SSE 或原始响应。每次仅改变指定因素；历史观测按“用例编号、厂商、精确模型、HTTP/SDK、思考与工具模式、日期”匹配，缺少任一必要条件的历史记录作为参考单列。

| 编号 | 操作与对照 | 判定与历史记录 |
|---|---|---|
| HM-01 | 固定无工具、可关闭思考的模型；扫 top_p=0、0.001、0.95、1、1.001。再在思考模式跑同组。 | 记录哪个边界报错、成功或被文档声明夹取。若返回不暴露生效值，实际夹取行为标“无法由该输出判定”。 |
| HM-02 | 对可稳定复述的“alphaXYZomega”设置唯一停止串 XYZ；分别请求流式、非流式。另测 16/17 个与 512/513 字节，单独测空串。 | 对照无停止串时是否可输出完整标记。记录截断位置、命中串及两种 stop_reason；未成功诱发命中则记未覆盖。 |
| HM-03 | 按相同提示发送 stream=true；另用客户端在中途主动断开并注明人为操作。 | 保存原始帧和结束记号。主动断连只测客户端的不完整处理，不能作为厂家服务异常记录。 |
| HM-04 | 原始 HTTP 测 max_tokens 缺省、null、0、1；固定 thinking 后分别测，不要求生成超长输出。 | 区分服务端校验、SDK 校验、截断、自动封顶和可用证据不足。1 token 下同时记 stop_reason 与 usage。 |
| HM-05 | 用固定无副作用客户端工具在可关闭思考的模型上建立成功对照，然后依次改工具定义的 input_schema、单个工具名、tool_choice 与 thinking。 | 保存原始 JSON 形状、400 参数路径、实际 tool_use 块。实例中仅出现一次工具调用不能证明“强制”。 |
| HM-06 | 同一轮真实工具调用后对照完整回传，再分别移走思考块、用错 ID、让文本块排在工具结果之前。 | 记录模型名称、是否进入下一轮、HTTP 码、错误字段；逐项保存 assistant 的 tool_use.id 与下一条 user 的 tool_result.tool_use_id；移除 thinking 后成功仅说明请求获受理，无法单凭状态码判断恢复过程。 |
| HM-07 | 对新生成的两张颜色相反小图，在各自已知支持的模型送入 user；分开测 assistant、Pro、file 引用。 | 对照文本请求，记录识别是否随图变、占位符、错误及 beta 头。跨模型结果仅归属对应模型。 |
| HM-08 | 发送相同长前缀，正常非流式后再跑两次流式，读取首帧及末个 message_delta。 | 缓存命中只在返回命中计数时确认；保留原始计数及推导公式，对照非流式统计口径与历史解析器假设。 |

上述条目均为文档证据和待执行用例，本次没有 API 实测数据。

每次记录用例 ID、来源批次、厂商、接口和区域、实际请求/响应模型、SDK 或原始 HTTP、思考与工具模式、时间、脱敏请求、响应或 SSE 原帧。区分拒绝、接受但效果未判定、可观察效果。关联历史记录时附原用例与原始证据位置；缺关键条件时标为待复现。

离线回放 HM-03/HM-08：H460–489 有 10 个命名事件，最后为 `message_stop`，其后还有 `[DONE]`；D api:129–149 有 7 个命名事件，包含 `ping`，止于 `message_stop`。两例最终 `message_delta.usage.output_tokens` 分别为 9、3。截去 `message_stop` 的 DeepSeek 样本应记不完整。华为工具示例以 glm-5.3 配 disabled（H508–510），与 H376 只列 enabled 冲突；该示例可核对 H524 与 H538 的 ID 配对，用作在线正控时应选支持的型号及开关。HM-06 按块 `index` 拼接 `delta.partial_json`，到 `content_block_stop` 再解析；保留完整 assistant 内容，下一条 user 中先放全部匹配的工具结果，再放文本（D api:115–117；G144–154）。

## 逐字段索引

同一字段在请求、同步响应、流式响应中分别列出。路径用点号连接，数组元素沿用字段名；联合类型以单元格里的 schema 名或华为原表行号定位分支。“必填”指所在对象分支。索引只列结构化定义，描述中的生效条件及文档冲突见前两节。“未在本节索引定位”需回查正文或指南。

### 请求

| 字段或行为 | 华为 Anthropic Messages | DeepSeek Anthropic Messages | 差异与待测点 |
|---|---|---|---|
| `max_tokens` | integer/null · 可选 〔L215〕 | 可选 · integer · ≥1 · nullable=true 〔create-message-request〕 | 逐列核对类型、分支与约束 |
| `messages` | object[] · 必填 〔L153〕 | 元素 · object 〔anthropic-user-message, anthropic-assistant-message, anthropic-system-message, anthropic-latest-reminder-message〕<br>必填 · array · 最少项 1 〔create-message-request〕 | 逐列核对类型、分支与约束 |
| `messages.content` | string/array · 必填 〔L158〕 | string 〔anthropic-text-content〕<br>元素 · object 〔anthropic-text-block, anthropic-image-block, anthropic-document-block, anthropic-tool-result-block, anthropic-thinking-block, anthropic-tool-use-block, anthropic-server-tool-use-block, anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block, anthropic-tool-addition-block〕<br>array · 最少项 1 〔anthropic-user-blocks, anthropic-assistant-blocks, anthropic-system-message-blocks〕<br>必填 〔anthropic-user-message, anthropic-assistant-message, anthropic-system-message〕<br>必填 · string 〔anthropic-latest-reminder-message〕 | 逐列核对类型、分支与约束 |
| `messages.content.caller` | 未在本节索引定位 | 可选 · object 〔anthropic-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.caller.type` | 未在本节索引定位 | 必填 · string · 枚举 ["direct"] 〔anthropic-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.citations` | 未在本节索引定位 | 元素 · object 〔anthropic-web-search-result-location〕<br>可选 · array · nullable=true 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.citations.cited_text` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.citations.encrypted_index` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.citations.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.citations.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_result_location"] 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.citations.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content` | string · 可选 〔L209〕 | string 〔anthropic-text-content〕<br>元素 · object 〔anthropic-text-block, anthropic-image-block, anthropic-tool-reference-block, anthropic-web-search-result, anthropic-web-search-tool-result-error〕<br>array 〔anthropic-tool-result-blocks〕<br>string · nullable=true · 枚举 [null] 〔anthropic-null-value〕<br>可选 〔anthropic-tool-result-block〕<br>必填 · array 〔anthropic-web-search-tool-result-block〕<br>object 〔anthropic-web-fetch-result, anthropic-web-fetch-tool-result-error〕<br>必填 〔anthropic-web-fetch-tool-result-block〕 | 逐列核对类型、分支与约束 |
| `messages.content.content.citations` | 未在本节索引定位 | 元素 · object 〔anthropic-web-search-result-location〕<br>可选 · array · nullable=true 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.citations.cited_text` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.citations.encrypted_index` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.citations.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.citations.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_result_location"] 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.citations.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.content` | 未在本节索引定位 | 必填 · object 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.content.source` | 未在本节索引定位 | 可选 · object 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.content.source.data` | 未在本节索引定位 | 可选 · string 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.content.source.media_type` | 未在本节索引定位 | 可选 · string · 枚举 ["text/plain"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.content.source.type` | 未在本节索引定位 | 可选 · string · 枚举 ["text"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.content.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.content.type` | 未在本节索引定位 | 可选 · string · 枚举 ["document"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.encrypted_content` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.error_code` | 未在本节索引定位 | 必填 · string · 枚举 ["invalid_tool_input","unavailable","max_uses_exceeded","too_many_requests","query_too_long","request_too_large"] 〔anthropic-web-search-tool-result-error〕<br>必填 · string · 枚举 ["url_not_accessible","url_not_allowed","unavailable"] 〔anthropic-web-fetch-tool-result-error〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.page_age` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.published_at` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.site_icon` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.site_name` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.snippet` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.source` | 未在本节索引定位 | object 〔anthropic-base-64-image-source, anthropic-url-image-source, anthropic-file-image-source〕<br>必填 〔anthropic-image-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.source.data` | 未在本节索引定位 | 必填 · string 〔anthropic-base-64-image-source〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.source.file_id` | 未在本节索引定位 | 必填 · string 〔anthropic-file-image-source〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.source.media_type` | 未在本节索引定位 | 必填 · string · 枚举 ["image/jpeg","image/png","image/gif","image/webp"] 〔anthropic-base-64-image-source〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.source.type` | 未在本节索引定位 | 必填 · string · 枚举 ["base64"] 〔anthropic-base-64-image-source〕<br>必填 · string · 枚举 ["url"] 〔anthropic-url-image-source〕<br>必填 · string · 枚举 ["file"] 〔anthropic-file-image-source〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.source.url` | 未在本节索引定位 | 必填 · string 〔anthropic-url-image-source〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.text` | 未在本节索引定位 | 必填 · string 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.title` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.tool_name` | 未在本节索引定位 | 必填 · string 〔anthropic-tool-reference-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.type` | 未在本节索引定位 | 必填 · string · 枚举 ["text"] 〔anthropic-text-block〕<br>必填 · string · 枚举 ["image"] 〔anthropic-image-block〕<br>必填 · string · 枚举 ["tool_reference"] 〔anthropic-tool-reference-block〕<br>必填 · string · 枚举 ["web_search_result"] 〔anthropic-web-search-result〕<br>必填 · string · 枚举 ["web_search_tool_result_error"] 〔anthropic-web-search-tool-result-error〕<br>必填 · string · 枚举 ["web_fetch_result"] 〔anthropic-web-fetch-result〕<br>必填 · string · 枚举 ["web_fetch_tool_result_error"] 〔anthropic-web-fetch-tool-result-error〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.content.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result, anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.id` | 未在本节索引定位 | 必填 · string 〔anthropic-tool-use-block, anthropic-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.input` | 未在本节索引定位 | 必填 〔anthropic-tool-use-block, anthropic-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.is_error` | 未在本节索引定位 | 可选 · boolean · nullable=true 〔anthropic-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.kind` | 未在本节索引定位 | string · 枚举 ["search","deep_search","read_link","image_search","deep_image_search"] 〔anthropic-deep-seek-web-tools-kind〕<br>可选 〔anthropic-server-tool-use-block, anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.name` | 未在本节索引定位 | 必填 · string 〔anthropic-tool-use-block〕<br>必填 · string · 枚举 ["web_search","web_fetch","deepseek_web_search","deepseek_read_url"] 〔anthropic-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.signature` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-thinking-block〕<br>可选 · string 〔anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.source` | object · content.type=image 时必填 〔L166〕 | object 〔anthropic-base-64-image-source, anthropic-url-image-source, anthropic-file-image-source, anthropic-file-document-source, anthropic-text-document-source〕<br>必填 〔anthropic-image-block, anthropic-document-block〕 | 逐列核对类型、分支与约束 |
| `messages.content.source.data` | string · source.type=base64 时必填 〔L203〕 | 必填 · string 〔anthropic-base-64-image-source, anthropic-text-document-source〕 | 逐列核对类型、分支与约束 |
| `messages.content.source.file_id` | 未在本节索引定位 | 必填 · string 〔anthropic-file-image-source, anthropic-file-document-source〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.source.media_type` | string · base64 时必填；Flash-1017 可用 image/jpeg、image/png、image/gif、image/webp；GLM-5.4 限 JPEG/PNG 〔H170–191、197–201〕 | 必填 · string · 枚举 ["image/jpeg","image/png","image/gif","image/webp"] 〔anthropic-base-64-image-source〕<br>可选 · string · 枚举 ["text/plain"] 〔anthropic-text-document-source〕 | 逐列核对类型、分支与约束 |
| `messages.content.source.type` | string · content.type=image 时必填 〔L192〕 | 必填 · string · 枚举 ["base64"] 〔anthropic-base-64-image-source〕<br>必填 · string · 枚举 ["url"] 〔anthropic-url-image-source〕<br>必填 · string · 枚举 ["file"] 〔anthropic-file-image-source, anthropic-file-document-source〕<br>必填 · string · 枚举 ["text"] 〔anthropic-text-document-source〕 | 逐列核对类型、分支与约束 |
| `messages.content.source.url` | string · source.type=url 时必填 〔L207〕 | 必填 · string 〔anthropic-url-image-source〕 | 逐列核对类型、分支与约束 |
| `messages.content.text` | 未在本节索引定位 | 必填 · string 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.thinking` | 未在本节索引定位 | 必填 · string 〔anthropic-thinking-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.title` | 未在本节索引定位 | 可选 · string 〔anthropic-document-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.tool` | 未在本节索引定位 | 必填 · object 〔anthropic-tool-addition-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.tool.name` | 未在本节索引定位 | 必填 · string 〔anthropic-tool-addition-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.tool.type` | 未在本节索引定位 | 必填 · string · 枚举 ["tool_reference"] 〔anthropic-tool-addition-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `messages.content.tool_use_id` | string · content.type=tool_result 时必填 〔L208〕 | 必填 · string 〔anthropic-tool-result-block, anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕 | 逐列核对类型、分支与约束 |
| `messages.content.type` | enum<string> · 必填 〔L159〕 | 必填 · string · 枚举 ["text"] 〔anthropic-text-block〕<br>必填 · string · 枚举 ["image"] 〔anthropic-image-block〕<br>必填 · string · 枚举 ["document"] 〔anthropic-document-block〕<br>必填 · string · 枚举 ["tool_result"] 〔anthropic-tool-result-block〕<br>必填 · string · 枚举 ["thinking"] 〔anthropic-thinking-block〕<br>必填 · string · 枚举 ["tool_use"] 〔anthropic-tool-use-block〕<br>必填 · string · 枚举 ["server_tool_use"] 〔anthropic-server-tool-use-block〕<br>必填 · string · 枚举 ["web_search_tool_result"] 〔anthropic-web-search-tool-result-block〕<br>必填 · string · 枚举 ["web_fetch_tool_result"] 〔anthropic-web-fetch-tool-result-block〕<br>必填 · string · 枚举 ["tool_addition"] 〔anthropic-tool-addition-block〕 | 逐列核对类型、分支与约束 |
| `messages.role` | enum<string> · 必填 〔L154〕 | 必填 · string · 枚举 ["user"] 〔anthropic-user-message〕<br>必填 · string · 枚举 ["assistant"] 〔anthropic-assistant-message〕<br>必填 · string · 枚举 ["system"] 〔anthropic-system-message〕<br>必填 · string · 枚举 ["latest_reminder"] 〔anthropic-latest-reminder-message〕 | 逐列核对类型、分支与约束 |
| `metadata` | 未在本节索引定位 | object · nullable=true 〔anthropic-metadata〕<br>可选 〔create-message-request〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `metadata.user_id` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-metadata〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `model` | string · 必填 〔L151〕 | 必填 · string 〔create-message-request〕 | 逐列核对类型、分支与约束 |
| `output_config` | 未在本节索引定位 | object · nullable=true 〔anthropic-output-config〕<br>可选 〔create-message-request〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `output_config.effort` | 未在本节索引定位 | 可选 · string · 枚举 ["none","minimal","low","medium","high","xhigh","ultra","max",null] · nullable=true 〔anthropic-output-config〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `reasoning_effort` | string · 可选 〔L241〕 | 未在本节索引定位 | 已有字段定义：华为 Anthropic Messages |
| `safety_check` | 未在本节索引定位 | 可选 · object · nullable=true 〔create-message-request〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `safety_check.level` | 未在本节索引定位 | 必填 · string · 枚举 ["low","high"] 〔create-message-request〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `stop_sequences` | string[] · 可选 〔L240〕 | 可选 · array · nullable=true · 最多项 16 〔create-message-request〕<br>元素 · string · 最短 1 〔create-message-request〕 | 逐列核对类型、分支与约束 |
| `stream` | boolean/null · 可选 〔L235〕 | 可选 · boolean · nullable=true · 默认 false 〔create-message-request〕 | 逐列核对类型、分支与约束 |
| `system` | string · 可选 〔L152〕 | string 〔anthropic-text-content〕<br>元素 · object 〔anthropic-text-block〕<br>array 〔anthropic-system-blocks〕<br>string · nullable=true · 枚举 [null] 〔anthropic-null-value〕<br>可选 〔create-message-request〕 | 逐列核对类型、分支与约束 |
| `system.citations` | 未在本节索引定位 | 元素 · object 〔anthropic-web-search-result-location〕<br>可选 · array · nullable=true 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `system.citations.cited_text` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `system.citations.encrypted_index` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `system.citations.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `system.citations.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_result_location"] 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `system.citations.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `system.text` | 未在本节索引定位 | 必填 · string 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `system.type` | 未在本节索引定位 | 必填 · string · 枚举 ["text"] 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `temperature` | number · 可选 · [0,2] 〔L221〕 | 可选 · number · nullable=true · ≥0 · ≤2 · 默认 1 〔create-message-request〕 | 逐列核对类型、分支与约束 |
| `thinking` | object · 可选 〔L210〕 | object · nullable=true 〔anthropic-thinking-config〕<br>可选 〔create-message-request〕 | 逐列核对类型、分支与约束 |
| `thinking.budget_tokens` | 未在本节索引定位 | 可选 · integer · ≥0 · nullable=true 〔anthropic-thinking-config〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `thinking.type` | string · 必填 〔L211〕 | 必填 · string · 枚举 ["enabled","disabled","adaptive"] 〔anthropic-thinking-config〕 | 逐列核对类型、分支与约束 |
| `title` | 未在本节索引定位 | 可选 · object · nullable=true 〔create-message-request〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `title.enabled` | 未在本节索引定位 | 必填 · boolean 〔create-message-request〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `tool_choice` | 未在本节索引定位 | object 〔anthropic-tool-choice-auto, anthropic-tool-choice-any, anthropic-tool-choice-named, anthropic-tool-choice-none〕<br>string · nullable=true · 枚举 [null] 〔anthropic-null-value〕<br>可选 〔create-message-request〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `tool_choice.disable_parallel_tool_use` | 未在本节索引定位 | 可选 · boolean · nullable=true 〔anthropic-tool-choice-auto, anthropic-tool-choice-any, anthropic-tool-choice-named〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `tool_choice.name` | 未在本节索引定位 | 必填 · string 〔anthropic-tool-choice-named〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `tool_choice.type` | 未在本节索引定位 | 必填 · string · 枚举 ["auto"] 〔anthropic-tool-choice-auto〕<br>必填 · string · 枚举 ["any"] 〔anthropic-tool-choice-any〕<br>必填 · string · 枚举 ["tool"] 〔anthropic-tool-choice-named〕<br>必填 · string · 枚举 ["none"] 〔anthropic-tool-choice-none〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `tools` | array · 可选 〔L261〕 | 元素 · object 〔anthropic-client-tool, anthropic-web-search-tool, anthropic-deep-seek-web-search-tool, anthropic-deep-seek-read-url-tool〕<br>可选 · array · nullable=true 〔create-message-request〕 | 逐列核对类型、分支与约束 |
| `tools.defer_loading` | 未在本节索引定位 | 可选 · boolean · nullable=true 〔anthropic-client-tool〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `tools.description` | string · 可选 〔L263〕 | 可选 · string · nullable=true 〔anthropic-client-tool〕 | 逐列核对类型、分支与约束 |
| `tools.input_schema` | object · 可选 〔L264〕 | 必填 · object 〔anthropic-client-tool〕 | 逐列核对类型、分支与约束 |
| `tools.max_uses` | 未在本节索引定位 | 可选 · integer · ≥0 · nullable=true 〔anthropic-web-search-tool〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `tools.name` | string · 必填 〔L262〕 | 必填 · string · 最短 1 · 最长 128 〔anthropic-client-tool〕<br>必填 · string · 枚举 ["web_search"] 〔anthropic-web-search-tool〕<br>可选 · string · 枚举 ["deepseek_web_search"] 〔anthropic-deep-seek-web-search-tool〕<br>可选 · string · 枚举 ["deepseek_read_url"] 〔anthropic-deep-seek-read-url-tool〕 | 逐列核对类型、分支与约束 |
| `tools.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_20250305","web_search_20260209"] 〔anthropic-web-search-tool〕<br>必填 · string · 枚举 ["deepseek_web_search"] 〔anthropic-deep-seek-web-search-tool〕<br>必填 · string · 枚举 ["deepseek_read_url"] 〔anthropic-deep-seek-read-url-tool〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `top_p` | float/null · 可选 · [0,1] 〔L227〕 | 可选 · number · nullable=true · >0 · ≤1 〔create-message-request〕 | 逐列核对类型、分支与约束 |

### 响应

| 字段或行为 | 华为 Anthropic Messages | DeepSeek Anthropic Messages | 差异与待测点 |
|---|---|---|---|
| `content` | array 〔L285〕 | 元素 · object 〔anthropic-text-block, anthropic-output-thinking-block, anthropic-tool-use-block, anthropic-output-server-tool-use-block, anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕<br>必填 · array 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `content.caller` | 未在本节索引定位 | 必填 · object 〔anthropic-output-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.caller.type` | 未在本节索引定位 | 必填 · string · 枚举 ["direct"] 〔anthropic-output-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.citations` | 未在本节索引定位 | 元素 · object 〔anthropic-web-search-result-location〕<br>可选 · array · nullable=true 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.citations.cited_text` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.citations.encrypted_index` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.citations.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.citations.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_result_location"] 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.citations.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content` | 未在本节索引定位 | 元素 · object 〔anthropic-web-search-result, anthropic-web-search-tool-result-error〕<br>必填 · array 〔anthropic-web-search-tool-result-block〕<br>object 〔anthropic-web-fetch-result, anthropic-web-fetch-tool-result-error〕<br>必填 〔anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.content` | 未在本节索引定位 | 必填 · object 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.content.source` | 未在本节索引定位 | 可选 · object 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.content.source.data` | 未在本节索引定位 | 可选 · string 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.content.source.media_type` | 未在本节索引定位 | 可选 · string · 枚举 ["text/plain"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.content.source.type` | 未在本节索引定位 | 可选 · string · 枚举 ["text"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.content.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.content.type` | 未在本节索引定位 | 可选 · string · 枚举 ["document"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.encrypted_content` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.error_code` | 未在本节索引定位 | 必填 · string · 枚举 ["invalid_tool_input","unavailable","max_uses_exceeded","too_many_requests","query_too_long","request_too_large"] 〔anthropic-web-search-tool-result-error〕<br>必填 · string · 枚举 ["url_not_accessible","url_not_allowed","unavailable"] 〔anthropic-web-fetch-tool-result-error〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.page_age` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.published_at` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.site_icon` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.site_name` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.snippet` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.title` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_result"] 〔anthropic-web-search-result〕<br>必填 · string · 枚举 ["web_search_tool_result_error"] 〔anthropic-web-search-tool-result-error〕<br>必填 · string · 枚举 ["web_fetch_result"] 〔anthropic-web-fetch-result〕<br>必填 · string · 枚举 ["web_fetch_tool_result_error"] 〔anthropic-web-fetch-tool-result-error〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.content.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result, anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.id` | string · tool_use 块 〔H294〕 | 必填 · string 〔anthropic-tool-use-block, anthropic-output-server-tool-use-block〕 | 逐列核对类型、分支与约束 |
| `content.input` | object · tool_use 块 〔H296〕 | 必填 〔anthropic-tool-use-block, anthropic-output-server-tool-use-block〕 | 逐列核对类型、分支与约束 |
| `content.kind` | 未在本节索引定位 | string · 枚举 ["search","deep_search","read_link","image_search","deep_image_search"] 〔anthropic-deep-seek-web-tools-kind〕<br>可选 〔anthropic-output-server-tool-use-block, anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.name` | string · tool_use 块 〔H295〕 | 必填 · string 〔anthropic-tool-use-block, anthropic-output-server-tool-use-block〕 | 逐列核对类型、分支与约束 |
| `content.signature` | string · thinking 块 〔H292〕 | 必填 · string 〔anthropic-output-thinking-block〕<br>可选 · string 〔anthropic-web-fetch-tool-result-block〕 | 逐列核对类型、分支与约束 |
| `content.text` | string · text 块 〔H293〕 | 必填 · string 〔anthropic-text-block〕 | 逐列核对类型、分支与约束 |
| `content.thinking` | string · thinking 块 〔H291〕 | 必填 · string 〔anthropic-output-thinking-block〕 | 逐列核对类型、分支与约束 |
| `content.tool_use_id` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content.type` | enum<string> · text / thinking / tool_use / tool_result 〔H286–290，同步响应字段表〕 | 必填 · string · 枚举 ["text"] 〔anthropic-text-block〕<br>必填 · string · 枚举 ["thinking"] 〔anthropic-output-thinking-block〕<br>必填 · string · 枚举 ["tool_use"] 〔anthropic-tool-use-block〕<br>必填 · string · 枚举 ["server_tool_use"] 〔anthropic-output-server-tool-use-block〕<br>必填 · string · 枚举 ["web_search_tool_result"] 〔anthropic-web-search-tool-result-block〕<br>必填 · string · 枚举 ["web_fetch_tool_result"] 〔anthropic-web-fetch-tool-result-block〕 | 逐列核对类型、分支与约束 |
| `id` | string 〔L281〕 | 必填 · string 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `model` | string 〔L284〕 | 必填 · string 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `role` | string 〔L283〕 | 必填 · string · 枚举 ["assistant"] 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `stop_details` | 未在本节索引定位 | object · nullable=true 〔anthropic-stop-details〕<br>可选 〔anthropic-message〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `stop_details.category` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-stop-details〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `stop_details.explanation` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-stop-details〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `stop_details.type` | 未在本节索引定位 | 必填 · string · 枚举 ["refusal"] 〔anthropic-stop-details〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `stop_reason` | enum<string>/null 〔L297〕 | 必填 · string · nullable=true · 枚举 ["end_turn","max_tokens","stop_sequence","tool_use","refusal",null] 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `stop_sequence` | string/null 〔L301〕 | 必填 · string · nullable=true 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `title` | 未在本节索引定位 | 可选 · string 〔anthropic-message〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `type` | enum<string> 〔L282〕 | 必填 · string · 枚举 ["message"] 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `usage` | object 〔L302〕 | object 〔anthropic-message-usage〕<br>必填 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `usage.cache_creation_input_tokens` | integer 〔L305〕 | 必填 · integer · 枚举 [0] 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `usage.cache_read_input_tokens` | integer 〔L306〕 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `usage.input_tokens` | integer 〔L304〕 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens` | integer 〔L303〕 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens_details` | 未在本节索引定位 | 可选 · object 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.output_tokens_details.safety_tokens` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.output_tokens_details.thinking_tokens` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use` | 未在本节索引定位 | 可选 · object 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use.tool_fetch` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use.tool_image_search` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use.tool_search` | 未在本节索引定位 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use.web_fetch_requests` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use.web_search_requests` | 未在本节索引定位 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.service_tier` | string 〔L307〕 | 必填 · string · 枚举 ["standard"] 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `usage.total_tokens` | integer 〔L308〕 | 未在本节索引定位 | 已有字段定义：华为 Anthropic Messages |

### 流式

| 字段或行为 | 华为 Anthropic Messages | DeepSeek Anthropic Messages | 差异与待测点 |
|---|---|---|---|
| `content_block` | object 〔L338〕 | object 〔anthropic-text-block, anthropic-output-thinking-block, anthropic-tool-use-block, anthropic-output-server-tool-use-block, anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕<br>必填 〔anthropic-content-block-start-event〕 | 逐列核对类型、分支与约束 |
| `content_block.caller` | 未在本节索引定位 | 必填 · object 〔anthropic-output-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.caller.type` | 未在本节索引定位 | 必填 · string · 枚举 ["direct"] 〔anthropic-output-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.citations` | 未在本节索引定位 | 元素 · object 〔anthropic-web-search-result-location〕<br>可选 · array · nullable=true 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.citations.cited_text` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.citations.encrypted_index` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.citations.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.citations.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_result_location"] 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.citations.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content` | 未在本节索引定位 | 元素 · object 〔anthropic-web-search-result, anthropic-web-search-tool-result-error〕<br>必填 · array 〔anthropic-web-search-tool-result-block〕<br>object 〔anthropic-web-fetch-result, anthropic-web-fetch-tool-result-error〕<br>必填 〔anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.content` | 未在本节索引定位 | 必填 · object 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.content.source` | 未在本节索引定位 | 可选 · object 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.content.source.data` | 未在本节索引定位 | 可选 · string 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.content.source.media_type` | 未在本节索引定位 | 可选 · string · 枚举 ["text/plain"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.content.source.type` | 未在本节索引定位 | 可选 · string · 枚举 ["text"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.content.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.content.type` | 未在本节索引定位 | 可选 · string · 枚举 ["document"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.encrypted_content` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.error_code` | 未在本节索引定位 | 必填 · string · 枚举 ["invalid_tool_input","unavailable","max_uses_exceeded","too_many_requests","query_too_long","request_too_large"] 〔anthropic-web-search-tool-result-error〕<br>必填 · string · 枚举 ["url_not_accessible","url_not_allowed","unavailable"] 〔anthropic-web-fetch-tool-result-error〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.page_age` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.published_at` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.site_icon` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.site_name` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.snippet` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.title` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_result"] 〔anthropic-web-search-result〕<br>必填 · string · 枚举 ["web_search_tool_result_error"] 〔anthropic-web-search-tool-result-error〕<br>必填 · string · 枚举 ["web_fetch_result"] 〔anthropic-web-fetch-result〕<br>必填 · string · 枚举 ["web_fetch_tool_result_error"] 〔anthropic-web-fetch-tool-result-error〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.content.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result, anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.id` | string 〔L342〕 | 必填 · string 〔anthropic-tool-use-block, anthropic-output-server-tool-use-block〕 | 逐列核对类型、分支与约束 |
| `content_block.input` | object 〔L344〕 | 必填 〔anthropic-tool-use-block, anthropic-output-server-tool-use-block〕 | 逐列核对类型、分支与约束 |
| `content_block.kind` | 未在本节索引定位 | string · 枚举 ["search","deep_search","read_link","image_search","deep_image_search"] 〔anthropic-deep-seek-web-tools-kind〕<br>可选 〔anthropic-output-server-tool-use-block, anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.name` | string 〔L343〕 | 必填 · string 〔anthropic-tool-use-block, anthropic-output-server-tool-use-block〕 | 逐列核对类型、分支与约束 |
| `content_block.signature` | 未在本节索引定位 | 必填 · string 〔anthropic-output-thinking-block〕<br>可选 · string 〔anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.text` | string 〔L341〕 | 必填 · string 〔anthropic-text-block〕 | 逐列核对类型、分支与约束 |
| `content_block.thinking` | string 〔L340〕 | 必填 · string 〔anthropic-output-thinking-block〕 | 逐列核对类型、分支与约束 |
| `content_block.tool_use_id` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `content_block.type` | string 〔L339〕 | 必填 · string · 枚举 ["text"] 〔anthropic-text-block〕<br>必填 · string · 枚举 ["thinking"] 〔anthropic-output-thinking-block〕<br>必填 · string · 枚举 ["tool_use"] 〔anthropic-tool-use-block〕<br>必填 · string · 枚举 ["server_tool_use"] 〔anthropic-output-server-tool-use-block〕<br>必填 · string · 枚举 ["web_search_tool_result"] 〔anthropic-web-search-tool-result-block〕<br>必填 · string · 枚举 ["web_fetch_tool_result"] 〔anthropic-web-fetch-tool-result-block〕 | 逐列核对类型、分支与约束 |
| `delta` | object 〔L347, L354〕 | object 〔anthropic-text-delta, anthropic-thinking-delta, anthropic-signature-delta, anthropic-input-json-delta, anthropic-citations-delta〕<br>必填 〔anthropic-content-block-delta-event〕<br>必填 · object 〔anthropic-message-delta-event〕 | 逐列核对类型、分支与约束 |
| `delta.citation` | 未在本节索引定位 | object 〔anthropic-web-search-result-location〕<br>必填 〔anthropic-citations-delta〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.citation.cited_text` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.citation.encrypted_index` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.citation.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.citation.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_result_location"] 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.citation.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.partial_json` | string 〔L350〕 | 必填 · string 〔anthropic-input-json-delta〕 | 逐列核对类型、分支与约束 |
| `delta.signature` | 未在本节索引定位 | 必填 · string 〔anthropic-signature-delta〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.stop_details` | 未在本节索引定位 | object · nullable=true 〔anthropic-stop-details〕<br>可选 〔anthropic-message-delta-event〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.stop_details.category` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-stop-details〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.stop_details.explanation` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-stop-details〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.stop_details.type` | 未在本节索引定位 | 必填 · string · 枚举 ["refusal"] 〔anthropic-stop-details〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.stop_reason` | string 〔L356〕 | 必填 · string · nullable=false · 枚举 ["end_turn","max_tokens","stop_sequence","tool_use","refusal"] 〔anthropic-message-delta-event〕 | 逐列核对类型、分支与约束 |
| `delta.stop_sequence` | string/null 〔L355〕 | 必填 · string · nullable=true 〔anthropic-message-delta-event〕 | 逐列核对类型、分支与约束 |
| `delta.text` | string 〔L349〕 | 必填 · string 〔anthropic-text-delta〕 | 逐列核对类型、分支与约束 |
| `delta.thinking` | 未在本节索引定位 | 必填 · string 〔anthropic-thinking-delta〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.title` | 未在本节索引定位 | 可选 · string 〔anthropic-message-delta-event〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `delta.type` | string 〔L348〕 | 必填 · string · 枚举 ["text_delta"] 〔anthropic-text-delta〕<br>必填 · string · 枚举 ["thinking_delta"] 〔anthropic-thinking-delta〕<br>必填 · string · 枚举 ["signature_delta"] 〔anthropic-signature-delta〕<br>必填 · string · 枚举 ["input_json_delta"] 〔anthropic-input-json-delta〕<br>必填 · string · 枚举 ["citations_delta"] 〔anthropic-citations-delta〕 | 逐列核对类型、分支与约束 |
| `event` | - 〔L313〕 | 未在本节索引定位 | 已有字段定义：华为 Anthropic Messages |
| `index` | integer 〔L337, L346, L352〕 | 必填 · integer · ≥0 〔anthropic-content-block-start-event, anthropic-content-block-delta-event, anthropic-content-block-stop-event〕 | 逐列核对类型、分支与约束 |
| `message` | object[] 〔L321〕 | object 〔anthropic-message〕<br>必填 〔anthropic-message-start-event〕 | 逐列核对类型、分支与约束 |
| `message.content` | array 〔L334〕 | 元素 · object 〔anthropic-text-block, anthropic-output-thinking-block, anthropic-tool-use-block, anthropic-output-server-tool-use-block, anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕<br>必填 · array 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `message.content.caller` | 未在本节索引定位 | 必填 · object 〔anthropic-output-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.caller.type` | 未在本节索引定位 | 必填 · string · 枚举 ["direct"] 〔anthropic-output-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.citations` | 未在本节索引定位 | 元素 · object 〔anthropic-web-search-result-location〕<br>可选 · array · nullable=true 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.citations.cited_text` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.citations.encrypted_index` | 未在本节索引定位 | 可选 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.citations.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.citations.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_result_location"] 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.citations.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result-location〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content` | 未在本节索引定位 | 元素 · object 〔anthropic-web-search-result, anthropic-web-search-tool-result-error〕<br>必填 · array 〔anthropic-web-search-tool-result-block〕<br>object 〔anthropic-web-fetch-result, anthropic-web-fetch-tool-result-error〕<br>必填 〔anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.content` | 未在本节索引定位 | 必填 · object 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.content.source` | 未在本节索引定位 | 可选 · object 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.content.source.data` | 未在本节索引定位 | 可选 · string 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.content.source.media_type` | 未在本节索引定位 | 可选 · string · 枚举 ["text/plain"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.content.source.type` | 未在本节索引定位 | 可选 · string · 枚举 ["text"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.content.title` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.content.type` | 未在本节索引定位 | 可选 · string · 枚举 ["document"] 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.encrypted_content` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.error_code` | 未在本节索引定位 | 必填 · string · 枚举 ["invalid_tool_input","unavailable","max_uses_exceeded","too_many_requests","query_too_long","request_too_large"] 〔anthropic-web-search-tool-result-error〕<br>必填 · string · 枚举 ["url_not_accessible","url_not_allowed","unavailable"] 〔anthropic-web-fetch-tool-result-error〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.page_age` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.published_at` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.site_icon` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.site_name` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.snippet` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.title` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.type` | 未在本节索引定位 | 必填 · string · 枚举 ["web_search_result"] 〔anthropic-web-search-result〕<br>必填 · string · 枚举 ["web_search_tool_result_error"] 〔anthropic-web-search-tool-result-error〕<br>必填 · string · 枚举 ["web_fetch_result"] 〔anthropic-web-fetch-result〕<br>必填 · string · 枚举 ["web_fetch_tool_result_error"] 〔anthropic-web-fetch-tool-result-error〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.content.url` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-result, anthropic-web-fetch-result〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.id` | 未在本节索引定位 | 必填 · string 〔anthropic-tool-use-block, anthropic-output-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.input` | 未在本节索引定位 | 必填 〔anthropic-tool-use-block, anthropic-output-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.kind` | 未在本节索引定位 | string · 枚举 ["search","deep_search","read_link","image_search","deep_image_search"] 〔anthropic-deep-seek-web-tools-kind〕<br>可选 〔anthropic-output-server-tool-use-block, anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.name` | 未在本节索引定位 | 必填 · string 〔anthropic-tool-use-block, anthropic-output-server-tool-use-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.signature` | 未在本节索引定位 | 必填 · string 〔anthropic-output-thinking-block〕<br>可选 · string 〔anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.text` | 未在本节索引定位 | 必填 · string 〔anthropic-text-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.thinking` | 未在本节索引定位 | 必填 · string 〔anthropic-output-thinking-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.tool_use_id` | 未在本节索引定位 | 必填 · string 〔anthropic-web-search-tool-result-block, anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.content.type` | 未在本节索引定位 | 必填 · string · 枚举 ["text"] 〔anthropic-text-block〕<br>必填 · string · 枚举 ["thinking"] 〔anthropic-output-thinking-block〕<br>必填 · string · 枚举 ["tool_use"] 〔anthropic-tool-use-block〕<br>必填 · string · 枚举 ["server_tool_use"] 〔anthropic-output-server-tool-use-block〕<br>必填 · string · 枚举 ["web_search_tool_result"] 〔anthropic-web-search-tool-result-block〕<br>必填 · string · 枚举 ["web_fetch_tool_result"] 〔anthropic-web-fetch-tool-result-block〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.id` | string 〔L322〕 | 必填 · string 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `message.model` | string 〔L325〕 | 必填 · string 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `message.role` | string 〔L324〕 | 必填 · string · 枚举 ["assistant"] 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `message.stop_details` | 未在本节索引定位 | object · nullable=true 〔anthropic-stop-details〕<br>可选 〔anthropic-message〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.stop_details.category` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-stop-details〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.stop_details.explanation` | 未在本节索引定位 | 可选 · string · nullable=true 〔anthropic-stop-details〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.stop_details.type` | 未在本节索引定位 | 必填 · string · 枚举 ["refusal"] 〔anthropic-stop-details〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.stop_reason` | enum<string>/null 〔L335〕 | 必填 · string · nullable=true · 枚举 ["end_turn","max_tokens","stop_sequence","tool_use","refusal",null] 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `message.stop_sequence` | string/null 〔L326〕 | 必填 · string · nullable=true 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `message.title` | 未在本节索引定位 | 可选 · string 〔anthropic-message〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.type` | string 〔L323〕 | 必填 · string · 枚举 ["message"] 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `message.usage` | object 〔L327〕 | object 〔anthropic-message-usage〕<br>必填 〔anthropic-message〕 | 逐列核对类型、分支与约束 |
| `message.usage.cache_creation_input_tokens` | integer 〔L330〕 | 必填 · integer · 枚举 [0] 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `message.usage.cache_read_input_tokens` | integer 〔L331〕 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `message.usage.input_tokens` | integer 〔L328〕 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `message.usage.output_tokens` | integer 〔L329〕 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `message.usage.output_tokens_details` | 未在本节索引定位 | 可选 · object 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.usage.output_tokens_details.safety_tokens` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.usage.output_tokens_details.thinking_tokens` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.usage.server_tool_use` | 未在本节索引定位 | 可选 · object 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.usage.server_tool_use.tool_fetch` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.usage.server_tool_use.tool_image_search` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.usage.server_tool_use.tool_search` | 未在本节索引定位 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.usage.server_tool_use.web_fetch_requests` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.usage.server_tool_use.web_search_requests` | 未在本节索引定位 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `message.usage.service_tier` | string 〔L332〕 | 必填 · string · 枚举 ["standard"] 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `message.usage.total_tokens` | integer 〔L333〕 | 未在本节索引定位 | 已有字段定义：华为 Anthropic Messages |
| `type` | string 〔L320, L336, L345, L351, L353, L367〕 | 必填 · string · 枚举 ["message_start"] 〔anthropic-message-start-event〕<br>必填 · string · 枚举 ["content_block_start"] 〔anthropic-content-block-start-event〕<br>必填 · string · 枚举 ["content_block_delta"] 〔anthropic-content-block-delta-event〕<br>必填 · string · 枚举 ["content_block_stop"] 〔anthropic-content-block-stop-event〕<br>必填 · string · 枚举 ["message_delta"] 〔anthropic-message-delta-event〕<br>必填 · string · 枚举 ["message_stop"] 〔anthropic-message-stop-event〕<br>必填 · string · 枚举 ["ping"] 〔anthropic-ping-event〕 | 逐列核对类型、分支与约束 |
| `usage` | 表列 enum&lt;string&gt;/null，后续行定义对象成员；message_delta 示例实际为对象 〔H361–366、484〕 | object 〔anthropic-message-usage〕<br>必填 〔anthropic-message-delta-event〕 | 逐列核对类型、分支与约束 |
| `usage.cache_creation_input_tokens` | integer 〔L364〕 | 必填 · integer · 枚举 [0] 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `usage.cache_read_input_tokens` | integer 〔L365〕 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `usage.input_tokens` | integer 〔L363〕 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens` | integer 〔L362〕 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 逐列核对类型、分支与约束 |
| `usage.output_tokens_details` | 未在本节索引定位 | 可选 · object 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.output_tokens_details.safety_tokens` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.output_tokens_details.thinking_tokens` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use` | 未在本节索引定位 | 可选 · object 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use.tool_fetch` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use.tool_image_search` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use.tool_search` | 未在本节索引定位 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use.web_fetch_requests` | 未在本节索引定位 | 可选 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.server_tool_use.web_search_requests` | 未在本节索引定位 | 必填 · integer · ≥0 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.service_tier` | 未在本节索引定位 | 必填 · string · 枚举 ["standard"] 〔anthropic-message-usage〕 | 已有字段定义：DeepSeek Anthropic Messages |
| `usage.total_tokens` | integer 〔L366〕 | 未在本节索引定位 | 已有字段定义：华为 Anthropic Messages |

## 证据来源

华为 H0、H1、H2、H3 对应下列官方 HTML。原登记 Markdown 本次返回 HTTP 403；HTML 证据为单独核对。L 为本次网页阅读行号，网页改版时可按章节与字段名定位。智谱 Z 与 DeepSeek D/G 的行号和 schema 名对应下列批次正文。

- H2 [华为 Anthropic Messages 官方字段表](https://support.huaweicloud.com/model-call-maas/model-call-022.html)

- [deepseek.anthropic.reference](https://api-docs.deepseek.com/zh-cn/api/create-message.md) · `deepseek/anthropic/api.md` · SHA-256 `1b0cdb2e5f4d2f885c6ca1d087e8e3d96b12dfad71078bcd8d6f6bd510bdcb91`

- [deepseek.anthropic.compatibility-guide](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api.md) · `deepseek/anthropic/compatibility.md` · SHA-256 `bef4ba76952d963b1bdb6391181e16293732d6a15a73156fed73bcc448fd9c73`

- [deepseek.chat.thinking_mode](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode.md) · `deepseek/common/thinking-mode.md` · SHA-256 `c2e5684064d385674cf1830f1007b3cc9172b2043307f88c7bcdb89e80440498`

- [deepseek.chat.tool_calls](https://api-docs.deepseek.com/zh-cn/guides/tool_calls.md) · `deepseek/common/tool-calls.md` · SHA-256 `046c2f53a0c8536f8f121b54e5a1ad8df4d92f359edf0765e9fbfbb75ee2181e`
