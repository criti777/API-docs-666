GET https://ark.cn-beijing.volces.com/api/v3/responses/{responseId}/input\_items

分页查询某次 Response 的所有输入项列表，返回创建 Response 时传入的 input 内容，以及通过 previous\_response\_id 关联的历史输入项。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

- API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。



## 请求参数

### Path 参数

responseId string 必选 | Response ID

要查询输入项的 Response ID。





### Query 参数

在 URL Query String 中传入。

after string | 起始游标

返回该 ID 之后的输入项，用于分页向后翻页。



before string | 结束游标

返回该 ID 之前的输入项，用于分页向前翻页。



include string[] | 附加返回字段

用于指定在响应中要额外包含的字段。部分接口默认返回基础字段，通过 include 可让服务端补充返回更多信息。

取值固定为 message.input\_image.image\_url。

注意

可选值：

- message.input\_image.image\_url：包含输入消息中的图像 URL。图像为 url 时返回 url；图像为 base64 编码时返回 base64 编码信息。



limit integer 默认值 20 | 单页数量

控制单次返回的最大项目数。

取值范围：[1, 100]



order string 默认值 desc | 排序方式

控制输入项的排序方式。

- asc：按照正序排列。

- desc：按照倒序排列。





## 响应参数

data object[] | 上下文元素列表

上下文元素列表，与创建模型请求时的 input（输入的元素列表）字段结构完全一致。

注意

如果请求中引用了 previous\_response\_id，服务器也会返回 previous\_response 包含的上下文。

输入的消息 object

发送给模型的消息，其中角色用于指示指令遵循的优先级层级。由 developer 或 system 角色给出的指令优先于 user 角色给出的指令。assistant 角色的消息通常被认为是模型在先前交互中生成的回复。

content string / object[] | 消息内容

data.content

用于生成回复的文本、图片、视频或文件输入，也可以包含先前助手的回复内容。

文本输入 string

文本类型的消息内容，直接传入字符串。



输入的内容列表 object[]

内容元素列表，可包含文本、图片、视频、文件和音频等多种模态输入。

输入模型的文本 object

输入给模型的文本内容。

text string | 文本

data.content.text

文本内容。



type string | 类型

data.content.type

内容类型，此处固定为 input\_text



translation\_options object | 翻译选项

data.content.translation\_options

翻译选项配置。





输入模型的图片 object

输入给模型的图片内容。支持通过 file\_id、image\_url 或 Base64 编码传入。

type string | 类型

data.content.type

内容类型，此处固定为 input\_image



detail string | 精度

data.content.detail

图片解析精度。可选值：low、high、xhigh。



file\_id string | 文件 ID

data.content.file\_id

文件 ID。

- 文件 ID 是通过 [Files API](https://ark.volcengine.com/region:cn-beijing/docs/upload-files-api)上传文件后返回的 id。

- file\_id 对应的文件类型需要和 type 保持一致，且文件状态需要为active。

- API Key 所属项目与 file\_id 上传时所属项目需保持一致



image\_pixel\_limit object | 像素限制

data.content.image\_pixel\_limit

图片像素限制配置。

max\_pixels integer | 最大像素

data.content.image\_pixel\_limit.max\_pixels

图片最大像素数，超出时等比例缩小。



min\_pixels integer | 最小像素

data.content.image\_pixel\_limit.min\_pixels

图片最小像素数，低于时等比例放大。





image\_url string | 图片地址

data.content.image\_url

图片 URL 或 Base64 编码（格式 data:image/{格式};base64,{编码}）





输入模型的音频 object

输入给模型的音频内容。支持通过 file\_id 或 audio\_url 传入。

type string | 类型

data.content.type

内容类型，此处固定为 input\_audio



audio\_url string | 音频地址

data.content.audio\_url

音频 URL 或 Base64 编码。



chunking\_strategy object | 分段策略

data.content.chunking\_strategy

音频分段策略配置。

type string | 类型

data.content.chunking\_strategy.type

分段策略类型，固定为 server\_vad（服务端 VAD）



prefix\_padding\_ms integer | 前置填充

data.content.chunking\_strategy.prefix\_padding\_ms

语音前置静音填充时长（毫秒）



silence\_duration\_ms integer | 静音时长

data.content.chunking\_strategy.silence\_duration\_ms

触发分段的静音持续时长（毫秒）



threshold number | 检测阈值

data.content.chunking\_strategy.threshold

VAD 检测阈值。





file\_id string | 文件 ID

data.content.file\_id

文件 ID。

- 文件 ID 是通过 [Files API](https://ark.volcengine.com/region:cn-beijing/docs/upload-files-api)上传文件后返回的 id。

- file\_id 对应的文件类型需要和 type 保持一致，且文件状态需要为active。

- API Key 所属项目与 file\_id 上传时所属项目需保持一致





输入模型的文件 object

输入给模型的文件内容。支持通过 file\_id、file\_data（Base64）或 file\_url 传入。

type string | 类型

data.content.type

内容类型，此处固定为 input\_file



file\_data string | 文件数据

data.content.file\_data

Base64 编码的文件内容（最大 50MB）



file\_id string | 文件 ID

data.content.file\_id

文件 ID。

- 文件 ID 是通过 [Files API](https://ark.volcengine.com/region:cn-beijing/docs/upload-files-api)上传文件后返回的 id。

- file\_id 对应的文件类型需要和 type 保持一致，且文件状态需要为active。

- API Key 所属项目与 file\_id 上传时所属项目需保持一致



file\_url string | 文件地址

data.content.file\_url

可访问的文件 URL（最大 50MB）



filename string | 文件名

data.content.filename

文件名称（使用 file\_data 时必传）





输入模型的视频 object

输入给模型的视频内容。支持通过 file\_id、video\_url 或 Base64 编码传入。

type string | 类型

data.content.type

内容类型，此处固定为 input\_video



video\_url string | 视频地址

data.content.video\_url

视频 URL 或 Base64 编码。



file\_id string | 文件 ID

data.content.file\_id

文件 ID。

- 文件 ID 是通过 [Files API](https://ark.volcengine.com/region:cn-beijing/docs/upload-files-api)上传文件后返回的 id。

- file\_id 对应的文件类型需要和 type 保持一致，且文件状态需要为active。

- API Key 所属项目与 file\_id 上传时所属项目需保持一致



fps number | 抽帧帧率

data.content.fps

取值范围：[0.2, 5]





模型文本输出 object

模型生成的文本输出，可在多轮对话中作为上下文回传。

type string | 类型

data.content.type

内容类型，此处固定为 output\_text



annotations object[] | 标注列表

data.content.annotations

文本附带的标注信息列表（如引用来源等）

网页引用 object

引用自互联网网页的标注信息。

title string | 标题

data.content.annotations.title

引用网页的标题。



type string | 类型

data.content.annotations.type

标注类型，此处固定为 url\_citation



url string | 网址

data.content.annotations.url

引用网页的 URL 地址。



cover\_image object | 封面图

data.content.annotations.cover\_image

网页封面图片信息。

height integer | 高度

data.content.annotations.cover\_image.height

封面图片高度（像素）



url string | 图片地址

data.content.annotations.cover\_image.url

封面图片的 URL 地址。



width integer | 宽度

data.content.annotations.cover\_image.width

封面图片宽度（像素）





freshness\_info string | 新鲜度

data.content.annotations.freshness\_info

内容新鲜度信息。



logo\_url string | Logo 地址

data.content.annotations.logo\_url

网站 Logo 图标地址。



mobile\_url string | 移动端地址

data.content.annotations.mobile\_url

移动端访问地址。



publish\_time string | 发布时间

data.content.annotations.publish\_time

网页发布时间。



site\_name string | 站点名

data.content.annotations.site\_name

站点名称。



summary string | 摘要

data.content.annotations.summary

网页内容摘要。





文档引用 object

引用自私域知识库文档的标注信息。

type string | 类型

data.content.annotations.type

标注类型，此处固定为 doc\_citation



chunk\_attachment object[] | 分块附件

data.content.annotations.chunk\_attachment

引用分块附带的附件信息列表。



chunk\_id integer | 分块 ID

data.content.annotations.chunk\_id

引用文档分块的 ID。



doc\_id string | 文档 ID

data.content.annotations.doc\_id

引用文档的 ID。



doc\_name string | 文档名

data.content.annotations.doc\_name

引用文档的名称。







text string | 文本内容

data.content.text

模型生成的文本内容。





模型思维链文本 object

模型思维链文本输出，可在多轮对话中作为上下文回传。

type string | 类型

data.content.type

内容类型，此处固定为 reasoning\_text



annotations object[] | 标注列表

data.content.annotations

思维链附带的标注信息列表。

网页引用 object

引用自互联网网页的标注信息。

title string | 标题

data.content.annotations.title

引用网页的标题。



type string | 类型

data.content.annotations.type

标注类型，此处固定为 url\_citation



url string | 网址

data.content.annotations.url

引用网页的 URL 地址。



cover\_image object | 封面图

data.content.annotations.cover\_image

网页封面图片信息。

height integer | 高度

data.content.annotations.cover\_image.height

封面图片高度（像素）



url string | 图片地址

data.content.annotations.cover\_image.url

封面图片的 URL 地址。



width integer | 宽度

data.content.annotations.cover\_image.width

封面图片宽度（像素）





freshness\_info string | 新鲜度

data.content.annotations.freshness\_info

内容新鲜度信息。



logo\_url string | Logo 地址

data.content.annotations.logo\_url

网站 Logo 图标地址。



mobile\_url string | 移动端地址

data.content.annotations.mobile\_url

移动端访问地址。



publish\_time string | 发布时间

data.content.annotations.publish\_time

网页发布时间。



site\_name string | 站点名

data.content.annotations.site\_name

站点名称。



summary string | 摘要

data.content.annotations.summary

网页内容摘要。





文档引用 object

引用自私域知识库文档的标注信息。

type string | 类型

data.content.annotations.type

标注类型，此处固定为 doc\_citation



chunk\_attachment object[] | 分块附件

data.content.annotations.chunk\_attachment

引用分块附带的附件信息列表。



chunk\_id integer | 分块 ID

data.content.annotations.chunk\_id

引用文档分块的 ID。



doc\_id string | 文档 ID

data.content.annotations.doc\_id

引用文档的 ID。



doc\_name string | 文档名

data.content.annotations.doc\_name

引用文档的名称。







text string | 文本内容

data.content.text

模型思维链文本内容。









id string | 条目 ID

data.id

输入条目的唯一 ID。



partial boolean | 续写模式

data.partial

是否启用续写模式（仅 assistant 角色支持）



phase string | 消息阶段

data.phase

标记 assistant 消息属于中间讲解还是最终回答。在回放 assistant 历史消息时，建议保留并原样回传该字段。可选值：commentary、final\_answer。



role string | 角色

data.role

输入消息的角色，可以是 user、system、assistant 或 developer



type string 默认值 message | 类型

data.type

输入元素类型，此处固定为 message。





函数调用记录 object

历史工具函数调用记录，用于多轮对话中回传模型之前发起的函数调用。

type string | 类型

data.type

输入元素类型，此处固定为 function\_call



arguments string | 参数

data.arguments

函数参数的 JSON 字符串。



call\_id string | 调用 ID

data.call\_id

函数工具调用的唯一标识 ID。



id string | 调用 ID

data.id

函数工具调用的唯一 ID。



name string | 函数名

data.name

要运行的函数名称。



namespace string | 命名空间

data.namespace

该函数所属的命名空间，用于回放命名空间内的函数调用。顶层函数无需传入。



status string | 状态

data.status

条目状态。可选值：in\_progress、completed、incomplete。





工具搜索调用 object

历史托管工具搜索调用记录，用于多轮对话中回放工具搜索过程。

arguments object | 调用参数

data.arguments

工具搜索的调用参数，以 JSON 对象承载，不是编码后的字符串。

- 已完成的调用包含非空的 paths 数组。

- 流式 response.output\_item.added 事件中的初始条目为 {}。



type string | 类型

data.type

输入元素类型，此处固定为 tool\_search\_call



call\_id string | 调用 ID

data.call\_id

托管工具搜索返回 null；回放托管搜索历史时，必须省略该字段或传 null。



execution string | 执行方式

data.execution

工具搜索的执行方式。

- server：由服务端执行托管工具搜索。不传、传 null 或空字符串时默认使用该值。

- client：由客户端执行工具搜索。回放历史时仅支持托管搜索。



id string | 条目 ID

data.id

输入条目的唯一 ID。



status string | 状态

data.status

条目状态。可选值：in\_progress、completed、incomplete。





工具搜索结果 object

历史工具搜索加载结果，用于多轮对话中回放已加载的工具定义。

tools object[] | 工具列表

data.tools

工具搜索加载的工具定义，包含完整的参数 Schema。回放历史时，需在对应的搜索调用之后提供非空列表。

函数工具 object

工具搜索加载的完整函数工具定义。

name string | 函数名

data.tools.name

供模型调用的函数名称。



type string | 类型

data.tools.type

工具类型标识，此处固定为 function。



defer\_loading boolean | 延迟加载

data.tools.defer\_loading

是否延迟加载该函数的完整参数定义。默认为 false。



description string | 函数描述

data.tools.description

函数的描述信息，帮助模型理解何时使用该函数。



parameters object | 参数定义

data.tools.parameters

函数参数定义，遵循 JSON Schema 格式。





工具命名空间 object

工具搜索加载的完整工具命名空间定义。

name string | 命名空间名称

data.tools.name

用于限定函数调用的命名空间名称。



tools object[] | 函数列表

data.tools.tools

该命名空间下的函数工具列表，不支持嵌套命名空间。

name string | 函数名

data.tools.tools.name

供模型调用的函数名称。



type string | 类型

data.tools.tools.type

工具类型标识，此处固定为 function。



defer\_loading boolean | 延迟加载

data.tools.tools.defer\_loading

是否延迟加载该函数的完整参数定义。默认为 false。



description string | 函数描述

data.tools.tools.description

函数的描述信息，帮助模型理解何时使用该函数。



parameters object | 参数定义

data.tools.tools.parameters

函数参数定义，遵循 JSON Schema 格式。





type string | 类型

data.tools.type

工具类型标识，此处固定为 namespace。



description string | 命名空间描述

data.tools.description

命名空间的描述信息，帮助模型理解何时使用该命名空间中的函数。







type string | 类型

data.type

输入元素类型，此处固定为 tool\_search\_output



call\_id string | 调用 ID

data.call\_id

托管工具搜索返回 null；回放托管搜索历史时，必须省略该字段或传 null。



execution string | 执行方式

data.execution

工具搜索的执行方式。

- server：由服务端执行托管工具搜索。不传、传 null 或空字符串时默认使用该值。

- client：由客户端执行工具搜索。



id string | 条目 ID

data.id

输入条目的唯一 ID。



status string | 状态

data.status

条目状态。可选值：in\_progress、completed、incomplete。





函数返回结果 object

工具函数返回的结果，用于将函数执行结果回传给模型。

type string | 类型

data.type

输入元素类型，此处固定为 function\_call\_output



call\_id string | 调用 ID

data.call\_id

函数工具调用的唯一标识 ID（与对应 function\_call 的 call\_id 一致）



id string | 条目 ID

data.id

函数返回结果的唯一 ID。



namespace string | 命名空间

data.namespace

该函数结果对应的命名空间。顶层函数无需传入。



output string / object[] | 输出结果

data.output

工具函数执行完成后返回给模型的结果内容。

文本输入 string

文本类型的工具函数返回内容，直接传入字符串。



输入的内容列表 object[]

内容元素列表，可包含文本、图片、文件和音频等多种模态输入。

输入模型的文本 object

输入给模型的文本内容。

text string | 文本

data.output.text

文本内容。



type string 默认值 input\_text | 类型

data.output.type

内容类型标识。

取值固定为 input\_text。



translation\_options object | 翻译选项

data.output.translation\_options

文本翻译选项，指定源语言与目标语言以启用翻译。





输入模型的图片 object

输入给模型的图片内容。支持通过 file\_id、image\_url 或 Base64 编码传入。

type string 默认值 input\_image | 类型

data.output.type

内容类型标识。

取值固定为 input\_image。



detail string | 精度

data.output.detail

图片解析精度，控制模型处理图片的清晰度与细节层级。可选值：auto、low、high、xhigh。

说明

不同模型默认取值及对应的具体像素区间，参见 [控制图片理解的精细度](https://ark.volcengine.com/region:cn-beijing/docs/image-understanding#bf4d9224)。



file\_id string | 文件 ID

data.output.file\_id

文件 ID。

- 文件 ID 是通过 [Files API](https://ark.volcengine.com/region:cn-beijing/docs/upload-files-api)上传文件后返回的 id。

- file\_id 对应的文件类型需要和 type 保持一致，且文件状态需要为active。

- API Key 所属项目与 file\_id 上传时所属项目需保持一致



image\_pixel\_limit object | 像素限制

data.output.image\_pixel\_limit

输入给模型的图片的像素范围，如不在此范围，图片会被等比例缩放至该范围。

注意

图片像素范围需在 [196, 36000000]，否则会直接报错。

- 生效优先级：高于 detail 字段，即同时配置 detail 与 image\_pixel\_limit 字段时，生效 image\_pixel\_limit 字段配置。

- 默认生效规则：若未设置 image\_pixel\_limit，则使用 detail 配置的值对应的 min\_pixels / max\_pixels 值。

max\_pixels integer | 最大像素

data.output.image\_pixel\_limit.max\_pixels

图片最大像素数，超出时等比例缩小。



min\_pixels integer | 最小像素

data.output.image\_pixel\_limit.min\_pixels

图片最小像素数，低于时等比例放大。





image\_url string | 图片地址

data.output.image\_url

图片 URL 或 Base64 编码（格式 data:image/{格式};base64,{编码}）





输入模型的音频 object

输入给模型的音频内容。支持通过 file\_id 或 audio\_url 传入。

type string | 类型

data.output.type

内容类型标识，用于区分 ContentItem 变体。

取值固定为 input\_audio。



audio\_url string | 音频地址

data.output.audio\_url

音频 URL 或 Base64 编码。



chunking\_strategy object | 分段策略

data.output.chunking\_strategy

音频分段策略配置。

type string | 类型

data.output.chunking\_strategy.type

分段策略类型，固定为 server\_vad（服务端 VAD）



prefix\_padding\_ms integer | 前置填充

data.output.chunking\_strategy.prefix\_padding\_ms

语音前置静音填充时长（毫秒）



silence\_duration\_ms integer | 静音时长

data.output.chunking\_strategy.silence\_duration\_ms

触发分段的静音持续时长（毫秒）



threshold number | 检测阈值

data.output.chunking\_strategy.threshold

VAD 检测阈值。





file\_id string | 文件 ID

data.output.file\_id

文件 ID。

- 文件 ID 是通过 [Files API](https://ark.volcengine.com/region:cn-beijing/docs/upload-files-api)上传文件后返回的 id。

- file\_id 对应的文件类型需要和 type 保持一致，且文件状态需要为active。

- API Key 所属项目与 file\_id 上传时所属项目需保持一致





输入模型的文件 object

输入给模型的文件内容。支持通过 file\_id、file\_data（Base64）或 file\_url 传入。

type string | 类型

data.output.type

内容项的类型标识。

取值固定为 input\_file。



file\_data string | 文件数据

data.output.file\_data

Base64 编码的文件内容。

说明

文件大小上限为 50 MB。



file\_id string | 文件 ID

data.output.file\_id

文件 ID。

- 文件 ID 是通过 [Files API](https://ark.volcengine.com/region:cn-beijing/docs/upload-files-api)上传文件后返回的 id。

- file\_id 对应的文件类型需要和 type 保持一致，且文件状态需要为active。

- API Key 所属项目与 file\_id 上传时所属项目需保持一致



file\_url string | 文件地址

data.output.file\_url

可访问的文件 URL。

说明

文件大小上限为 50 MB。



filename string | 文件名

data.output.filename

文件名称。

说明

使用 file\_data 传入文件内容时必传。





模型文本输出 object

模型生成的文本输出，可在多轮对话中作为上下文回传。

type string 默认值 output\_text | 类型

data.output.type

内容类型标识。

取值固定为 output\_text。



annotations object[] | 标注列表

data.output.annotations

文本附带的标注信息列表（如引用来源等）

网页引用 object

引用自互联网网页的标注信息。

title string | 标题

data.output.annotations.title

引用网页的标题。



type string | 类型

data.output.annotations.type

标注类型，此处固定为 url\_citation



url string | 网址

data.output.annotations.url

引用网页的 URL 地址。



cover\_image object | 封面图

data.output.annotations.cover\_image

网页封面图片信息。

height integer | 高度

data.output.annotations.cover\_image.height

封面图片高度（像素）



url string | 图片地址

data.output.annotations.cover\_image.url

封面图片的 URL 地址。



width integer | 宽度

data.output.annotations.cover\_image.width

封面图片宽度（像素）





freshness\_info string | 新鲜度

data.output.annotations.freshness\_info

内容新鲜度信息。



logo\_url string | Logo 地址

data.output.annotations.logo\_url

网站 Logo 图标地址。



mobile\_url string | 移动端地址

data.output.annotations.mobile\_url

移动端访问地址。



publish\_time string | 发布时间

data.output.annotations.publish\_time

网页发布时间。



site\_name string | 站点名

data.output.annotations.site\_name

站点名称。



summary string | 摘要

data.output.annotations.summary

网页内容摘要。





文档引用 object

引用自私域知识库文档的标注信息。

type string | 类型

data.output.annotations.type

标注类型，此处固定为 doc\_citation



chunk\_attachment object[] | 分块附件

data.output.annotations.chunk\_attachment

引用分块附带的附件信息列表。



chunk\_id integer | 分块 ID

data.output.annotations.chunk\_id

引用文档分块的 ID。



doc\_id string | 文档 ID

data.output.annotations.doc\_id

引用文档的 ID。



doc\_name string | 文档名

data.output.annotations.doc\_name

引用文档的名称。







text string | 文本内容

data.output.text

模型生成的文本内容。





模型思维链文本 object

模型思维链文本输出，可在多轮对话中作为上下文回传。

type string 默认值 reasoning\_text | 类型

data.output.type

内容类型标识。

取值固定为 reasoning\_text。



annotations object[] | 标注列表

data.output.annotations

思维链附带的标注信息列表。

网页引用 object

引用自互联网网页的标注信息。

title string | 标题

data.output.annotations.title

引用网页的标题。



type string | 类型

data.output.annotations.type

标注类型，此处固定为 url\_citation



url string | 网址

data.output.annotations.url

引用网页的 URL 地址。



cover\_image object | 封面图

data.output.annotations.cover\_image

网页封面图片信息。

height integer | 高度

data.output.annotations.cover\_image.height

封面图片高度（像素）



url string | 图片地址

data.output.annotations.cover\_image.url

封面图片的 URL 地址。



width integer | 宽度

data.output.annotations.cover\_image.width

封面图片宽度（像素）





freshness\_info string | 新鲜度

data.output.annotations.freshness\_info

内容新鲜度信息。



logo\_url string | Logo 地址

data.output.annotations.logo\_url

网站 Logo 图标地址。



mobile\_url string | 移动端地址

data.output.annotations.mobile\_url

移动端访问地址。



publish\_time string | 发布时间

data.output.annotations.publish\_time

网页发布时间。



site\_name string | 站点名

data.output.annotations.site\_name

站点名称。



summary string | 摘要

data.output.annotations.summary

网页内容摘要。





文档引用 object

引用自私域知识库文档的标注信息。

type string | 类型

data.output.annotations.type

标注类型，此处固定为 doc\_citation



chunk\_attachment object[] | 分块附件

data.output.annotations.chunk\_attachment

引用分块附带的附件信息列表。



chunk\_id integer | 分块 ID

data.output.annotations.chunk\_id

引用文档分块的 ID。



doc\_id string | 文档 ID

data.output.annotations.doc\_id

引用文档的 ID。



doc\_name string | 文档名

data.output.annotations.doc\_name

引用文档的名称。







text string | 文本内容

data.output.text

模型思维链文本内容。









status string | 状态

data.status

条目状态。可选值：in\_progress、completed、incomplete。





模型思维链信息 object

在模型生成响应时使用的思维链信息。如果需要手动管理，需要设置该字段，以便在后续的对话中进行管理。

status string | 状态

data.status

推理内容的状态。可选值：in\_progress、completed、incomplete。



type string | 类型

data.type

输入元素类型，此处固定为 reasoning



content object[] | 推理内容

data.content

推理过程的内容元素列表。

模型回答文本 object

模型生成的最终回答文本。

type string | 类型

data.content.type

内容类型，此处固定为 output\_text



annotations object[] | 标注列表

data.content.annotations

文本附带的标注信息列表（如引用来源等）

网页引用 object

引用自互联网网页的标注信息。

title string | 标题

data.content.annotations.title

引用网页的标题。



type string | 类型

data.content.annotations.type

标注类型，此处固定为 url\_citation



url string | 网址

data.content.annotations.url

引用网页的 URL 地址。



cover\_image object | 封面图

data.content.annotations.cover\_image

网页封面图片信息。

height integer | 高度

data.content.annotations.cover\_image.height

封面图片高度（像素）



url string | 图片地址

data.content.annotations.cover\_image.url

封面图片的 URL 地址。



width integer | 宽度

data.content.annotations.cover\_image.width

封面图片宽度（像素）





freshness\_info string | 新鲜度

data.content.annotations.freshness\_info

内容新鲜度信息。



logo\_url string | Logo 地址

data.content.annotations.logo\_url

网站 Logo 图标地址。



mobile\_url string | 移动端地址

data.content.annotations.mobile\_url

移动端访问地址。



publish\_time string | 发布时间

data.content.annotations.publish\_time

网页发布时间。



site\_name string | 站点名

data.content.annotations.site\_name

站点名称。



summary string | 摘要

data.content.annotations.summary

网页内容摘要。





文档引用 object

引用自私域知识库文档的标注信息。

type string | 类型

data.content.annotations.type

标注类型，此处固定为 doc\_citation



chunk\_attachment object[] | 分块附件

data.content.annotations.chunk\_attachment

引用分块附带的附件信息列表。



chunk\_id integer | 分块 ID

data.content.annotations.chunk\_id

引用文档分块的 ID。



doc\_id string | 文档 ID

data.content.annotations.doc\_id

引用文档的 ID。



doc\_name string | 文档名

data.content.annotations.doc\_name

引用文档的名称。







text string | 文本内容

data.content.text

模型生成的文本内容。





模型思维链文本 object

模型生成的思维链文本。

type string | 类型

data.content.type

内容类型，此处固定为 reasoning\_text



annotations object[] | 标注列表

data.content.annotations

思维链附带的标注信息列表。

网页引用 object

引用自互联网网页的标注信息。

title string | 标题

data.content.annotations.title

引用网页的标题。



type string | 类型

data.content.annotations.type

标注类型，此处固定为 url\_citation



url string | 网址

data.content.annotations.url

引用网页的 URL 地址。



cover\_image object | 封面图

data.content.annotations.cover\_image

网页封面图片信息。

height integer | 高度

data.content.annotations.cover\_image.height

封面图片高度（像素）



url string | 图片地址

data.content.annotations.cover\_image.url

封面图片的 URL 地址。



width integer | 宽度

data.content.annotations.cover\_image.width

封面图片宽度（像素）





freshness\_info string | 新鲜度

data.content.annotations.freshness\_info

内容新鲜度信息。



logo\_url string | Logo 地址

data.content.annotations.logo\_url

网站 Logo 图标地址。



mobile\_url string | 移动端地址

data.content.annotations.mobile\_url

移动端访问地址。



publish\_time string | 发布时间

data.content.annotations.publish\_time

网页发布时间。



site\_name string | 站点名

data.content.annotations.site\_name

站点名称。



summary string | 摘要

data.content.annotations.summary

网页内容摘要。





文档引用 object

引用自私域知识库文档的标注信息。

type string | 类型

data.content.annotations.type

标注类型，此处固定为 doc\_citation



chunk\_attachment object[] | 分块附件

data.content.annotations.chunk\_attachment

引用分块附带的附件信息列表。



chunk\_id integer | 分块 ID

data.content.annotations.chunk\_id

引用文档分块的 ID。



doc\_id string | 文档 ID

data.content.annotations.doc\_id

引用文档的 ID。



doc\_name string | 文档名

data.content.annotations.doc\_name

引用文档的名称。







text string | 文本内容

data.content.text

模型思维链文本内容。







encrypted\_content string | 加密思维链

data.encrypted\_content

经加密及压缩处理后的思维链内容原文，用于多轮复用。



id string | 推理 ID

data.id

推理内容的唯一标识 ID。



summary object[] | 推理摘要

data.summary

推理内容摘要列表。

type string | 类型

data.summary.type

摘要片段类型，固定为 summary\_text



text string | 摘要文本

data.summary.text

思维链摘要文本内容。







MCP 审批请求 object

历史 MCP 工具审批请求记录，用于多轮对话上下文回传。

arguments string | 调用参数

data.arguments

工具调用参数的 JSON 字符串。



name string | 工具名

data.name

待运行的工具名称。



server\_label string | 服务标签

data.server\_label

发起请求的 MCP Server 标签。



type string | 类型

data.type

输入元素类型，此处固定为 mcp\_approval\_request



id string | 请求 ID

data.id

审批请求的唯一 ID。





MCP 审批响应 object

历史 MCP 工具审批响应记录，回传给模型后据此决定是否调用工具。

approval\_request\_id string | 请求 ID

data.approval\_request\_id

被回应的审批请求 ID。



approve boolean | 是否批准

data.approve

是否批准该工具调用请求。



type string | 类型

data.type

输入元素类型，此处固定为 mcp\_approval\_response



id string | 响应 ID

data.id

审批响应的唯一 ID。



reason string | 决策理由

data.reason

决策理由（可选）





MCP 工具清单 object

历史 MCP 工具清单记录，用于多轮对话上下文回传。

server\_label string | 服务标签

data.server\_label

MCP Server 标签。



type string | 类型

data.type

输入元素类型，此处固定为 mcp\_list\_tools



error string | 错误信息

data.error

MCP Server 无法返回工具列表时的错误信息。



id string | 列表 ID

data.id

工具列表的唯一 ID。



tools object[] | 工具列表

data.tools

该 MCP Server 上可用的工具列表。

name string | 工具名

data.tools.name

工具名称。



annotations object | 注解信息

data.tools.annotations

工具的附加注解信息。



description string | 工具描述

data.tools.description

工具的功能描述。



input\_schema object | 入参 Schema

data.tools.input\_schema

描述工具入参的 JSON Schema。







MCP 工具调用 object

历史 MCP 工具调用记录，用于多轮对话上下文回传。

name string | 工具名

data.name

实际运行的工具名称。



server\_label string | 服务标签

data.server\_label

运行工具的 MCP Server 标签。



type string | 类型

data.type

输入元素类型，此处固定为 mcp\_call



arguments string | 调用参数

data.arguments

传递给工具的调用参数 JSON 字符串。通过 response.mcp\_call\_arguments.delta 流式追加，初始 output\_item.added 事件可能不携带该字段。



error string | 错误信息

data.error

工具调用失败时的错误信息。



id string | 调用 ID

data.id

工具调用的唯一 ID。



output string | 返回结果

data.output

工具调用的返回结果。







first\_id string | 首条 ID

列表中第一条数据的 ID。



last\_id string | 末条 ID

列表中最后一条数据的 ID。



object string | 对象类型

固定为 list



has\_more boolean | 是否有更多

标识是否还有更多数据未返回。

- true：存在未返回的数据。

- false：已返回全部数据。





默认

include+order

发起调试等同于请求真实调用，可能产生云产品费用，请谨慎操作！

Request

cURL

```
RESP_ID="your_responses_id"
curl "https://ark.cn-beijing.volces.com/api/v3/responses/$RESP_ID/input_items" \
  -H "Authorization: Bearer $ARK_API_KEY" \
  -H 'Content-Type: application/json'
```

立即调试

Response

```
{
    "object": "list",
    "data": [
        {
            "type": "message",
            "role": "assistant",
            "content": [
                {
                    "type": "output_text",
                    "text": "# 《赤焰与金瞳》（原创歌曲）  \n\n## 【歌词】  \n**前奏**：（风铃声+轻柔吉他，混入草甸风声与狐的轻鸣，营造荒野静谧感）  \n\n**主歌1**：  \n风掠过草甸 卷碎金的光  \n红发垂落 如燃麦的浪  \n白裙褶皱里 藏星尘的痒（雀斑似星芒在衣间摇晃）  \n你金瞳映我 怯生生的惶  \n软爪碰衣角 微凉的惊惶  \n刹那间 心跳与狐步 同频轻响  \n\n\n**副歌**：  \n我们是彼此 遗失的镜像  \n红焰吻金瞳 把孤独熔成糖  \n草尖雾吻醒 晨露的谎  \n原来灵魂 会在荒野 长出相契模样  \n\n\n**主歌2**：  \n你的绒毛 裹住我所有流亡（过往的孤单在暖绒里松绑）  \n我的指尖 数过你耳尖的霜（狐耳薄霜落满时光的凉）  \n风揉碎故事 入暮色褶皱（光阴在草浪里悄悄流淌）  \n我们对望 连影子都 依偎成诗章  \n\n\n**副歌（重复）**：  \n我们是彼此 救赎的镜像  \n红焰暖金瞳 把长夜酿成糖  \n野花吻过风 风吻旧时光  \n原来心跳 会在荒野 开出共生花房  \n\n\n**桥段**：  \n星子跌进 你琥珀眼眶（狐眼盛着整片银河的光）  \n我把名字 系你尾尖摇晃（尾尖颤动时 名字轻响）  \n世界褪色成 黑白默片旧场  \n唯有我们 红得滚烫 亮得倔强  \n\n\n**副歌（升调重复）**：  \n我们是彼此 救赎的镜像  \n红焰暖金瞳 把长夜酿成糖  \n野花吻过风 风吻旧时光  \n原来心跳 会在荒野 开出共生花房  \n\n\n**尾声**：  \n风又掠草甸 卷碎金的光  \n红发与狐焰 烧亮整片穹苍  \n白裙和绒毛 织柔软的网  \n从此荒野 有了名字 叫“我们的故乡”  \n\n\n## 【旋律与编曲建议】  \n- **风格**：民谣+梦幻流行，以“自然治愈感”为核心，融合轻摇滚的情感张力。  \n- **乐器**：  \n  - 主歌：尼龙弦吉他（分解和弦，如Em→C→G→D的温柔进行）+ 低音竖琴（点缀空灵）。  \n  - 副歌：加入弦乐群（小提琴/中提琴铺底）+ 轻柔鼓点（增强节奏共鸣）。  \n  - 桥段：暂撤鼓组，用人声+钢琴（单音游走）+ 环境音效（狐鸣/风声采样），营造“荒野私语”的私密感。  \n  - 尾声：回归吉他+风铃，余韵如草甸晚风，温柔消散。  \n- **人声**：主歌用“叙事式气声”（像在耳边轻诉），副歌渐强至“爆发式柔腔”（传递灵魂共振的力量），桥段加入轻微咽音（增强脆弱与倔强的对比）。  \n\n\n## 【创作灵感】  \n画面中红发女孩与红狐的“共生感”是核心：她们是彼此的镜像（红发与狐火同色，雀斑与狐瞳同亮），在荒野里完成了“孤独的熔解”与“灵魂的相契”。歌曲用“熔糖”“开花房”“织网”等意象，把“陪伴”升华为“生命的救赎”，让画面的温暖在旋律里具象成可触摸的情感——就像风掠过草甸时，所有孤独都被红焰与金瞳酿成了糖。  \n\n\n（若需简谱或Demo制作思路，可进一步细化～）"
                }
            ],
            "status": "completed",
            "id": "msg_0217****"
        },
        {
            "type": "message",
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": "再创作一首歌"
                }
            ],
            "id": "msg_0217****"
        },
        {
            "type": "message",
            "role": "assistant",
            "content": [
                {
                    "type": "output_text",
                    "text": "这张图片呈现了**一位红发女孩与一只红狐亲密依偎**的温馨场景，氛围柔和治愈：  \n\n### 人物与动物细节：  \n- **女孩**：有着浓密蓬松的**红棕色长发**（色泽与狐狸皮毛呼应），脸上点缀着浅褐色雀斑，身着**轻柔的白色（或米白色）衣衫**（衣料褶皱自然，显柔和质感）。她双眼轻闭，神情恬静温柔，脸颊亲昵地贴靠狐狸头部，姿态满是信赖与温情。  \n- **红狐**：毛色鲜亮且层次丰富——主体为暖调红棕色，脸部、颈部及胸前覆盖**蓬松的白色绒毛**，耳朵尖端呈**黑色**，耳内侧是浅棕与黑色相间的细腻纹理；眼睛是**琥珀色（或金黄带黑瞳）**，明亮有神，黑色鼻尖与搭在女孩衣袖上的**黑色爪子**（可见部分），让它更显灵动真实。狐狸头部微微侧转，却与女孩脸紧密相靠，似在回应这份亲昵。  \n\n\n### 场景与氛围：  \n背景是**朦胧的自然草地**（枯黄与绿意交织的草植，因虚化处理更显悠远静谧），柔和的光线（偏暖调）笼罩画面，焦点完全落在人与狐的亲密互动上。整体氛围**温暖、和谐、治愈**，传递出人与动物间信任亲昵的美好瞬间，仿佛时间在此刻静止。  \n\n\n画面通过色彩呼应（女孩红发与狐狸皮毛）、姿态互动（依偎贴靠），构建出诗意且宁静的“共生感”，细节（雀斑、狐的爪/耳纹理）让场景更具真实与感染力。"
                }
            ],
            "status": "completed",
            "id": "msg_0217****"
        },
        {
            "type": "message",
            "role": "user",
            "content": [
                {
                    "type": "input_text",
                    "text": "你看见了什么？"
                },
                {
                    "type": "input_image"
                }
            ],
            "id": "msg_0217****"
        }
    ],
    "first_id": "msg_****d2d1",
    "last_id": "msg_****6c67",
    "has_more": false
}
```
