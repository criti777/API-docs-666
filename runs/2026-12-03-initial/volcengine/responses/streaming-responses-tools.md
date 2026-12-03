工具调用相关的流式事件。

## 工具调用（通用）

### response.agent\_tool\_call.in\_progress

当 Agent 工具调用进行中时触发的事件。

item\_id string | 调用项 ID

response.agent\_tool\_call.in\_progress.item\_id

正在处理的 Agent 工具调用项的 ID。



name string | 工具名称

response.agent\_tool\_call.in\_progress.name

Agent 工具的名称。



output\_index integer | 输出项索引

response.agent\_tool\_call.in\_progress.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.agent\_tool\_call.in\_progress.sequence\_number

事件的序列号。



type string | 事件类型

response.agent\_tool\_call.in\_progress.type

事件的类型，总是 response.agent\_tool\_call.in\_progress





### response.agent\_tool\_call.completed

当 Agent 工具调用完成时触发的事件。

item\_id string | 调用项 ID

response.agent\_tool\_call.completed.item\_id

已完成的 Agent 工具调用项的 ID。



name string | 工具名称

response.agent\_tool\_call.completed.name

Agent 工具的名称。



output\_index integer | 输出项索引

response.agent\_tool\_call.completed.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.agent\_tool\_call.completed.sequence\_number

事件的序列号。



type string | 事件类型

response.agent\_tool\_call.completed.type

事件的类型，总是 response.agent\_tool\_call.completed





### response.function\_call\_arguments.delta

存在函数调用参数片段时触发。

item\_id string | 输出项 ID

response.function\_call\_arguments.delta.item\_id

所属输出项的唯一 ID。



output\_index integer | 输出项索引

response.function\_call\_arguments.delta.output\_index

所属输出项的列表索引。



sequence\_number integer | 序列号

response.function\_call\_arguments.delta.sequence\_number

事件的序列号。



type string | 事件类型

response.function\_call\_arguments.delta.type

事件的类型，总是 response.function\_call\_arguments.delta



delta string | 参数增量

response.function\_call\_arguments.delta.delta

本次新增的函数调用参数增量片段。





### response.function\_call\_arguments.done

当函数调用参数完成时触发。

item\_id string | 输出项 ID

response.function\_call\_arguments.done.item\_id

所属输出项的唯一 ID。



output\_index integer | 输出项索引

response.function\_call\_arguments.done.output\_index

所属输出项的列表索引。



sequence\_number integer | 序列号

response.function\_call\_arguments.done.sequence\_number

事件的序列号。



type string | 事件类型

response.function\_call\_arguments.done.type

事件的类型，总是 response.function\_call\_arguments.done



arguments string | 函数参数

response.function\_call\_arguments.done.arguments

函数调用的完整参数。





## 工具调用（web\_search）

### response.web\_search\_call.in\_progress

当联网搜索工具调用进行中时触发的事件。

item\_id string | 调用项 ID

response.web\_search\_call.in\_progress.item\_id

本事件关联的调用项的 ID。



output\_index integer | 输出项索引

response.web\_search\_call.in\_progress.output\_index

本事件关联的输出项的索引。



sequence\_number integer | 序列号

response.web\_search\_call.in\_progress.sequence\_number

事件的序列号。



type string | 事件类型

response.web\_search\_call.in\_progress.type

事件的类型，总是 response.web\_search\_call.in\_progress





### response.web\_search\_call.searching

当联网搜索工具正在执行搜索时触发的事件。

item\_id string | 调用项 ID

response.web\_search\_call.searching.item\_id

本事件关联的调用项的 ID。



output\_index integer | 输出项索引

response.web\_search\_call.searching.output\_index

本事件关联的输出项的索引。



sequence\_number integer | 序列号

response.web\_search\_call.searching.sequence\_number

事件的序列号。



type string | 事件类型

response.web\_search\_call.searching.type

事件的类型，总是 response.web\_search\_call.searching





### response.web\_search\_call.completed

当联网搜索工具调用完成时触发的事件。

item\_id string | 调用项 ID

response.web\_search\_call.completed.item\_id

本事件关联的调用项的 ID。



output\_index integer | 输出项索引

response.web\_search\_call.completed.output\_index

本事件关联的输出项的索引。



sequence\_number integer | 序列号

response.web\_search\_call.completed.sequence\_number

事件的序列号。



type string | 事件类型

response.web\_search\_call.completed.type

事件的类型，总是 response.web\_search\_call.completed





## 工具调用（knowledge\_search）

### response.knowledge\_search\_call.in\_progress

当知识库检索工具调用进行中时触发的事件。

item\_id string | 调用项 ID

response.knowledge\_search\_call.in\_progress.item\_id

正在处理的知识库检索调用项的 ID。



output\_index integer | 输出项索引

response.knowledge\_search\_call.in\_progress.output\_index

正在处理的输出项的索引。



sequence\_number integer | 序列号

response.knowledge\_search\_call.in\_progress.sequence\_number

事件的序列号。



type string | 事件类型

response.knowledge\_search\_call.in\_progress.type

事件的类型，总是 response.knowledge\_search\_call.in\_progress





### response.knowledge\_search\_call.searching

当知识库检索工具正在执行检索时触发的事件。

item\_id string | 调用项 ID

response.knowledge\_search\_call.searching.item\_id

正在执行检索的知识库检索调用项的 ID。



output\_index integer | 输出项索引

response.knowledge\_search\_call.searching.output\_index

正在执行检索的输出项的索引。



sequence\_number integer | 序列号

response.knowledge\_search\_call.searching.sequence\_number

事件的序列号。



type string | 事件类型

response.knowledge\_search\_call.searching.type

事件的类型，总是 response.knowledge\_search\_call.searching





### response.knowledge\_search\_call.completed

当知识库检索工具调用完成时触发的事件。

item\_id string | 调用项 ID

response.knowledge\_search\_call.completed.item\_id

已完成的知识库检索调用项的 ID。



output\_index integer | 输出项索引

response.knowledge\_search\_call.completed.output\_index

已完成的输出项的索引。



sequence\_number integer | 序列号

response.knowledge\_search\_call.completed.sequence\_number

事件的序列号。



type string | 事件类型

response.knowledge\_search\_call.completed.type

事件的类型，总是 response.knowledge\_search\_call.completed





### response.knowledge\_search\_call.failed

当知识库检索工具调用失败时触发的事件。

item\_id string | 调用项 ID

response.knowledge\_search\_call.failed.item\_id

失败的知识库检索调用项的 ID。



output\_index integer | 输出项索引

response.knowledge\_search\_call.failed.output\_index

失败的输出项的索引。



sequence\_number integer | 序列号

response.knowledge\_search\_call.failed.sequence\_number

事件的序列号。



type string | 事件类型

response.knowledge\_search\_call.failed.type

事件的类型，总是 response.knowledge\_search\_call.failed





## 工具调用（image\_process）

### response.image\_process\_call.in\_progress

当图像处理工具调用进行中时触发的事件。

item\_id string | 调用项 ID

response.image\_process\_call.in\_progress.item\_id

本事件关联的调用项的 ID。



output\_index integer | 输出项索引

response.image\_process\_call.in\_progress.output\_index

本事件关联的输出项的索引。



sequence\_number integer | 序列号

response.image\_process\_call.in\_progress.sequence\_number

事件的序列号。



type string | 事件类型

response.image\_process\_call.in\_progress.type

事件的类型，总是 response.image\_process\_call.in\_progress





### response.image\_process\_call.progressing

当图像处理工具正在处理图像时触发的事件。

action object | 处理动作

response.image\_process\_call.progressing.action

正在执行的图像处理动作信息。

type string | 类型

response.image\_process\_call.progressing.action.type

图像处理动作类型。



result\_image\_url string | 结果图地址

response.image\_process\_call.progressing.action.result\_image\_url

处理后图像的 URL 地址。





arguments object | 处理参数

response.image\_process\_call.progressing.arguments

图像处理动作的输入参数。



item\_id string | 调用项 ID

response.image\_process\_call.progressing.item\_id

本事件关联的调用项的 ID。



output\_index integer | 输出项索引

response.image\_process\_call.progressing.output\_index

本事件关联的输出项的索引。



sequence\_number integer | 序列号

response.image\_process\_call.progressing.sequence\_number

事件的序列号。



type string | 事件类型

response.image\_process\_call.progressing.type

事件的类型，总是 response.image\_process\_call.progressing





### response.image\_process\_call.completed

当图像处理工具调用完成时触发的事件。

action object | 处理动作

response.image\_process\_call.completed.action

已完成的图像处理动作信息。

type string | 类型

response.image\_process\_call.completed.action.type

图像处理动作类型。



result\_image\_url string | 结果图地址

response.image\_process\_call.completed.action.result\_image\_url

处理后图像的 URL 地址。





arguments object | 处理参数

response.image\_process\_call.completed.arguments

图像处理动作的输入参数。



item\_id string | 调用项 ID

response.image\_process\_call.completed.item\_id

本事件关联的调用项的 ID。



output\_index integer | 输出项索引

response.image\_process\_call.completed.output\_index

本事件关联的输出项的索引。



sequence\_number integer | 序列号

response.image\_process\_call.completed.sequence\_number

事件的序列号。



type string | 事件类型

response.image\_process\_call.completed.type

事件的类型，总是 response.image\_process\_call.completed





## 工具调用（doubao\_app\_call）

### response.doubao\_app\_call.in\_progress

当豆包应用调用进行中时触发的事件。

feature string | 调用功能

response.doubao\_app\_call.in\_progress.feature

豆包应用调用所使用的功能名。



item\_id string | 调用项 ID

response.doubao\_app\_call.in\_progress.item\_id

正在处理的豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call.in\_progress.output\_index

正在处理的输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call.in\_progress.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call.in\_progress.type

事件的类型，总是 response.doubao\_app\_call.in\_progress





### response.doubao\_app\_call.completed

当豆包应用调用完成时触发的事件。

blocks object[] | 内容块列表

response.doubao\_app\_call.completed.blocks

豆包应用调用产出的全部内容块。

文本输出 object

豆包应用产出的文本输出内容块。

type string | 类型

response.doubao\_app\_call.completed.blocks.type

内容块类型标识符。

取值固定为 output\_text。



id string | 块 ID

response.doubao\_app\_call.completed.blocks.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call.completed.blocks.parent\_id

所属父级条目的 ID。



status string | 状态

response.doubao\_app\_call.completed.blocks.status

内容块状态。



text string | 文本内容

response.doubao\_app\_call.completed.blocks.text





思维链文本 object

豆包应用产出的思维链文本内容块。

type string | 类型

response.doubao\_app\_call.completed.blocks.type

内容块类型标识符。

取值固定为 reasoning\_text。



id string | 块 ID

response.doubao\_app\_call.completed.blocks.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call.completed.blocks.parent\_id

所属父级条目的 ID。



reasoning\_text string | 思考文本

response.doubao\_app\_call.completed.blocks.reasoning\_text

思维链文本内容。



status string | 状态

response.doubao\_app\_call.completed.blocks.status

内容块状态。





搜索过程 object

豆包应用 AI 搜索过程产出的内容块。

type string | 类型

response.doubao\_app\_call.completed.blocks.type

内容块类型标识符。

取值固定为 search。



id string | 块 ID

response.doubao\_app\_call.completed.blocks.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call.completed.blocks.parent\_id

所属父级条目的 ID。



queries string[] | 查询语句

response.doubao\_app\_call.completed.blocks.queries

搜索查询语句列表。



results object[] | 搜索结果

response.doubao\_app\_call.completed.blocks.results

搜索结果列表。

text\_card object | 文本卡片

response.doubao\_app\_call.completed.blocks.results.text\_card

文本卡片形式的搜索结果。

sitename string | 站点名

response.doubao\_app\_call.completed.blocks.results.text\_card.sitename

来源站点名称。



title string | 标题

response.doubao\_app\_call.completed.blocks.results.text\_card.title

搜索结果标题。



url string | 网址

response.doubao\_app\_call.completed.blocks.results.text\_card.url

搜索结果 URL 地址。







status string | 状态

response.doubao\_app\_call.completed.blocks.status

内容块状态。



summary string | 搜索总结

response.doubao\_app\_call.completed.blocks.summary

AI 搜索过程中对本轮搜索结果的总结性文字，概括从搜索结果中提取的核心信息。





推理搜索过程 object

豆包应用推理搜索过程产出的内容块。

type string | 类型

response.doubao\_app\_call.completed.blocks.type

内容块类型。

取值固定为 reasoning\_search。



id string | 块 ID

response.doubao\_app\_call.completed.blocks.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call.completed.blocks.parent\_id

所属父级条目的 ID。



queries string[] | 查询语句

response.doubao\_app\_call.completed.blocks.queries

搜索查询语句列表。



results object[] | 搜索结果

response.doubao\_app\_call.completed.blocks.results

搜索结果列表。

text\_card object | 文本卡片

response.doubao\_app\_call.completed.blocks.results.text\_card

文本卡片形式的搜索结果。

sitename string | 站点名

response.doubao\_app\_call.completed.blocks.results.text\_card.sitename

来源站点名称。



title string | 标题

response.doubao\_app\_call.completed.blocks.results.text\_card.title

搜索结果标题。



url string | 网址

response.doubao\_app\_call.completed.blocks.results.text\_card.url

搜索结果 URL 地址。







status string | 状态

response.doubao\_app\_call.completed.blocks.status

推理搜索内容块的处理状态。可选值：in\_progress、searching、completed、incomplete、failed。



summary string | 搜索总结

response.doubao\_app\_call.completed.blocks.summary

推理搜索过程中对本轮搜索结果的总结性文字，概括从搜索结果中提取的核心信息。







feature string | 调用功能

response.doubao\_app\_call.completed.feature

豆包应用调用所使用的功能名。



item\_id string | 调用项 ID

response.doubao\_app\_call.completed.item\_id

已完成的豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call.completed.output\_index

已完成的输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call.completed.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call.completed.type

事件的类型，总是 response.doubao\_app\_call.completed





### response.doubao\_app\_call.failed

当豆包应用调用失败时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call.failed.item\_id

失败的豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call.failed.output\_index

失败的输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call.failed.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call.failed.type

事件的类型，总是 response.doubao\_app\_call.failed



error\_message string | 错误信息

response.doubao\_app\_call.failed.error\_message

失败原因的描述信息。





### response.doubao\_app\_call\_block.added

当豆包应用调用新增一个内容块时触发的事件。

block object | 内容块

response.doubao\_app\_call\_block.added.block

新增的内容块。

文本输出 object

豆包应用产出的文本输出内容块。

type string | 类型

response.doubao\_app\_call\_block.added.block.type

内容块类型标识符。

取值固定为 output\_text。



id string | 块 ID

response.doubao\_app\_call\_block.added.block.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call\_block.added.block.parent\_id

所属父级条目的 ID。



status string | 状态

response.doubao\_app\_call\_block.added.block.status

内容块状态。



text string | 文本内容

response.doubao\_app\_call\_block.added.block.text





思维链文本 object

豆包应用产出的思维链文本内容块。

type string | 类型

response.doubao\_app\_call\_block.added.block.type

内容块类型标识符。

取值固定为 reasoning\_text。



id string | 块 ID

response.doubao\_app\_call\_block.added.block.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call\_block.added.block.parent\_id

所属父级条目的 ID。



reasoning\_text string | 思考文本

response.doubao\_app\_call\_block.added.block.reasoning\_text

思维链文本内容。



status string | 状态

response.doubao\_app\_call\_block.added.block.status

内容块状态。





搜索过程 object

豆包应用 AI 搜索过程产出的内容块。

type string | 类型

response.doubao\_app\_call\_block.added.block.type

内容块类型标识符。

取值固定为 search。



id string | 块 ID

response.doubao\_app\_call\_block.added.block.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call\_block.added.block.parent\_id

所属父级条目的 ID。



queries string[] | 查询语句

response.doubao\_app\_call\_block.added.block.queries

搜索查询语句列表。



results object[] | 搜索结果

response.doubao\_app\_call\_block.added.block.results

搜索结果列表。

text\_card object | 文本卡片

response.doubao\_app\_call\_block.added.block.results.text\_card

文本卡片形式的搜索结果。

sitename string | 站点名

response.doubao\_app\_call\_block.added.block.results.text\_card.sitename

来源站点名称。



title string | 标题

response.doubao\_app\_call\_block.added.block.results.text\_card.title

搜索结果标题。



url string | 网址

response.doubao\_app\_call\_block.added.block.results.text\_card.url

搜索结果 URL 地址。







status string | 状态

response.doubao\_app\_call\_block.added.block.status

内容块状态。



summary string | 搜索总结

response.doubao\_app\_call\_block.added.block.summary

AI 搜索过程中对本轮搜索结果的总结性文字，概括从搜索结果中提取的核心信息。





推理搜索过程 object

豆包应用推理搜索过程产出的内容块。

type string | 类型

response.doubao\_app\_call\_block.added.block.type

内容块类型。

取值固定为 reasoning\_search。



id string | 块 ID

response.doubao\_app\_call\_block.added.block.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call\_block.added.block.parent\_id

所属父级条目的 ID。



queries string[] | 查询语句

response.doubao\_app\_call\_block.added.block.queries

搜索查询语句列表。



results object[] | 搜索结果

response.doubao\_app\_call\_block.added.block.results

搜索结果列表。

text\_card object | 文本卡片

response.doubao\_app\_call\_block.added.block.results.text\_card

文本卡片形式的搜索结果。

sitename string | 站点名

response.doubao\_app\_call\_block.added.block.results.text\_card.sitename

来源站点名称。



title string | 标题

response.doubao\_app\_call\_block.added.block.results.text\_card.title

搜索结果标题。



url string | 网址

response.doubao\_app\_call\_block.added.block.results.text\_card.url

搜索结果 URL 地址。







status string | 状态

response.doubao\_app\_call\_block.added.block.status

推理搜索内容块的处理状态。可选值：in\_progress、searching、completed、incomplete、failed。



summary string | 搜索总结

response.doubao\_app\_call\_block.added.block.summary

推理搜索过程中对本轮搜索结果的总结性文字，概括从搜索结果中提取的核心信息。







item\_id string | 调用项 ID

response.doubao\_app\_call\_block.added.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_block.added.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call\_block.added.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_block.added.type

事件的类型，总是 response.doubao\_app\_call\_block.added





### response.doubao\_app\_call\_block.done

当豆包应用调用的内容块完成时触发的事件。

block object | 内容块

response.doubao\_app\_call\_block.done.block

已完成的内容块。

文本输出 object

豆包应用产出的文本输出内容块。

type string | 类型

response.doubao\_app\_call\_block.done.block.type

内容块类型标识符。

取值固定为 output\_text。



id string | 块 ID

response.doubao\_app\_call\_block.done.block.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call\_block.done.block.parent\_id

所属父级条目的 ID。



status string | 状态

response.doubao\_app\_call\_block.done.block.status

内容块状态。



text string | 文本内容

response.doubao\_app\_call\_block.done.block.text





思维链文本 object

豆包应用产出的思维链文本内容块。

type string | 类型

response.doubao\_app\_call\_block.done.block.type

内容块类型标识符。

取值固定为 reasoning\_text。



id string | 块 ID

response.doubao\_app\_call\_block.done.block.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call\_block.done.block.parent\_id

所属父级条目的 ID。



reasoning\_text string | 思考文本

response.doubao\_app\_call\_block.done.block.reasoning\_text

思维链文本内容。



status string | 状态

response.doubao\_app\_call\_block.done.block.status

内容块状态。





搜索过程 object

豆包应用 AI 搜索过程产出的内容块。

type string | 类型

response.doubao\_app\_call\_block.done.block.type

内容块类型标识符。

取值固定为 search。



id string | 块 ID

response.doubao\_app\_call\_block.done.block.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call\_block.done.block.parent\_id

所属父级条目的 ID。



queries string[] | 查询语句

response.doubao\_app\_call\_block.done.block.queries

搜索查询语句列表。



results object[] | 搜索结果

response.doubao\_app\_call\_block.done.block.results

搜索结果列表。

text\_card object | 文本卡片

response.doubao\_app\_call\_block.done.block.results.text\_card

文本卡片形式的搜索结果。

sitename string | 站点名

response.doubao\_app\_call\_block.done.block.results.text\_card.sitename

来源站点名称。



title string | 标题

response.doubao\_app\_call\_block.done.block.results.text\_card.title

搜索结果标题。



url string | 网址

response.doubao\_app\_call\_block.done.block.results.text\_card.url

搜索结果 URL 地址。







status string | 状态

response.doubao\_app\_call\_block.done.block.status

内容块状态。



summary string | 搜索总结

response.doubao\_app\_call\_block.done.block.summary

AI 搜索过程中对本轮搜索结果的总结性文字，概括从搜索结果中提取的核心信息。





推理搜索过程 object

豆包应用推理搜索过程产出的内容块。

type string | 类型

response.doubao\_app\_call\_block.done.block.type

内容块类型。

取值固定为 reasoning\_search。



id string | 块 ID

response.doubao\_app\_call\_block.done.block.id

内容块的唯一标识。



parent\_id string | 父级 ID

response.doubao\_app\_call\_block.done.block.parent\_id

所属父级条目的 ID。



queries string[] | 查询语句

response.doubao\_app\_call\_block.done.block.queries

搜索查询语句列表。



results object[] | 搜索结果

response.doubao\_app\_call\_block.done.block.results

搜索结果列表。

text\_card object | 文本卡片

response.doubao\_app\_call\_block.done.block.results.text\_card

文本卡片形式的搜索结果。

sitename string | 站点名

response.doubao\_app\_call\_block.done.block.results.text\_card.sitename

来源站点名称。



title string | 标题

response.doubao\_app\_call\_block.done.block.results.text\_card.title

搜索结果标题。



url string | 网址

response.doubao\_app\_call\_block.done.block.results.text\_card.url

搜索结果 URL 地址。







status string | 状态

response.doubao\_app\_call\_block.done.block.status

推理搜索内容块的处理状态。可选值：in\_progress、searching、completed、incomplete、failed。



summary string | 搜索总结

response.doubao\_app\_call\_block.done.block.summary

推理搜索过程中对本轮搜索结果的总结性文字，概括从搜索结果中提取的核心信息。







item\_id string | 调用项 ID

response.doubao\_app\_call\_block.done.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_block.done.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call\_block.done.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_block.done.type

事件的类型，总是 response.doubao\_app\_call\_block.done





### response.doubao\_app\_call\_output\_text.delta

当豆包应用调用的输出文本片段新增时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call\_output\_text.delta.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_output\_text.delta.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call\_output\_text.delta.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_output\_text.delta.type

事件的类型，总是 response.doubao\_app\_call\_output\_text.delta



block\_index integer | 块索引

response.doubao\_app\_call\_output\_text.delta.block\_index

所属内容块的索引。



delta string | 文本增量

response.doubao\_app\_call\_output\_text.delta.delta

本次新增的输出文本片段。





### response.doubao\_app\_call\_output\_text.done

当豆包应用调用的输出文本完成时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call\_output\_text.done.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_output\_text.done.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call\_output\_text.done.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_output\_text.done.type

事件的类型，总是 response.doubao\_app\_call\_output\_text.done



block\_index integer | 块索引

response.doubao\_app\_call\_output\_text.done.block\_index

所属内容块的索引。



text string | 完整文本

response.doubao\_app\_call\_output\_text.done.text

完整的输出文本内容。





### response.doubao\_app\_call\_reasoning\_search.in\_progress

当豆包应用调用的推理搜索进行中时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call\_reasoning\_search.in\_progress.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_reasoning\_search.in\_progress.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call\_reasoning\_search.in\_progress.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_reasoning\_search.in\_progress.type

事件的类型，总是 response.doubao\_app\_call\_reasoning\_search.in\_progress



block\_index integer | 块索引

response.doubao\_app\_call\_reasoning\_search.in\_progress.block\_index

所属内容块的索引。





### response.doubao\_app\_call\_reasoning\_search.searching

当豆包应用调用的推理搜索正在执行时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call\_reasoning\_search.searching.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_reasoning\_search.searching.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call\_reasoning\_search.searching.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_reasoning\_search.searching.type

事件的类型，总是 response.doubao\_app\_call\_reasoning\_search.searching



block\_index integer | 块索引

response.doubao\_app\_call\_reasoning\_search.searching.block\_index

所属内容块的索引。



searching\_state string | 搜索状态

response.doubao\_app\_call\_reasoning\_search.searching.searching\_state

搜索阶段的状态描述。





### response.doubao\_app\_call\_reasoning\_search.completed

当豆包应用调用的推理搜索完成时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call\_reasoning\_search.completed.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_reasoning\_search.completed.output\_index

所属输出项的索引。



queries string[] | 查询语句

response.doubao\_app\_call\_reasoning\_search.completed.queries

执行的搜索查询。



results object[] | 搜索结果

response.doubao\_app\_call\_reasoning\_search.completed.results

搜索结果列表。

text\_card object | 文本卡片

response.doubao\_app\_call\_reasoning\_search.completed.results.text\_card

文本卡片形式的搜索结果。

sitename string | 站点名

response.doubao\_app\_call\_reasoning\_search.completed.results.text\_card.sitename

来源站点名称。



title string | 标题

response.doubao\_app\_call\_reasoning\_search.completed.results.text\_card.title

搜索结果标题。



url string | 网址

response.doubao\_app\_call\_reasoning\_search.completed.results.text\_card.url

搜索结果 URL 地址。







sequence\_number integer | 序列号

response.doubao\_app\_call\_reasoning\_search.completed.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_reasoning\_search.completed.type

事件的类型，总是 response.doubao\_app\_call\_reasoning\_search.completed



block\_index integer | 块索引

response.doubao\_app\_call\_reasoning\_search.completed.block\_index

所属内容块的索引。



summary string | 搜索摘要

response.doubao\_app\_call\_reasoning\_search.completed.summary

推理搜索的摘要。





### response.doubao\_app\_call\_reasoning\_text.delta

当豆包应用调用的推理文本片段新增时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call\_reasoning\_text.delta.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_reasoning\_text.delta.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call\_reasoning\_text.delta.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_reasoning\_text.delta.type

事件的类型，总是 response.doubao\_app\_call\_reasoning\_text.delta



block\_index integer | 块索引

response.doubao\_app\_call\_reasoning\_text.delta.block\_index

所属内容块的索引。



delta string | 推理增量

response.doubao\_app\_call\_reasoning\_text.delta.delta

本次新增的推理文本片段。





### response.doubao\_app\_call\_reasoning\_text.done

当豆包应用调用的推理文本完成时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call\_reasoning\_text.done.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_reasoning\_text.done.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call\_reasoning\_text.done.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_reasoning\_text.done.type

事件的类型，总是 response.doubao\_app\_call\_reasoning\_text.done



block\_index integer | 块索引

response.doubao\_app\_call\_reasoning\_text.done.block\_index

所属内容块的索引。



text string | 推理文本

response.doubao\_app\_call\_reasoning\_text.done.text

完整的推理文本内容。





### response.doubao\_app\_call\_search.in\_progress

当豆包应用调用的搜索进行中时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call\_search.in\_progress.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_search.in\_progress.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call\_search.in\_progress.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_search.in\_progress.type

事件的类型，总是 response.doubao\_app\_call\_search.in\_progress



block\_index integer | 块索引

response.doubao\_app\_call\_search.in\_progress.block\_index

所属内容块的索引。





### response.doubao\_app\_call\_search.searching

当豆包应用调用的搜索正在执行时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call\_search.searching.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_search.searching.output\_index

所属输出项的索引。



sequence\_number integer | 序列号

response.doubao\_app\_call\_search.searching.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_search.searching.type

事件的类型，总是 response.doubao\_app\_call\_search.searching



block\_index integer | 块索引

response.doubao\_app\_call\_search.searching.block\_index

所属内容块的索引。



searching\_state string | 搜索状态

response.doubao\_app\_call\_search.searching.searching\_state

搜索阶段的状态描述。





### response.doubao\_app\_call\_search.completed

当豆包应用调用的搜索完成时触发的事件。

item\_id string | 调用项 ID

response.doubao\_app\_call\_search.completed.item\_id

豆包应用调用项的 ID。



output\_index integer | 输出项索引

response.doubao\_app\_call\_search.completed.output\_index

所属输出项的索引。



queries string[] | 查询语句

response.doubao\_app\_call\_search.completed.queries

执行的搜索查询。



results object[] | 搜索结果

response.doubao\_app\_call\_search.completed.results

搜索结果列表。

text\_card object | 文本卡片

response.doubao\_app\_call\_search.completed.results.text\_card

文本卡片形式的搜索结果。

sitename string | 站点名

response.doubao\_app\_call\_search.completed.results.text\_card.sitename

来源站点名称。



title string | 标题

response.doubao\_app\_call\_search.completed.results.text\_card.title

搜索结果标题。



url string | 网址

response.doubao\_app\_call\_search.completed.results.text\_card.url

搜索结果 URL 地址。







sequence\_number integer | 序列号

response.doubao\_app\_call\_search.completed.sequence\_number

事件的序列号。



type string | 事件类型

response.doubao\_app\_call\_search.completed.type

事件的类型，总是 response.doubao\_app\_call\_search.completed



block\_index integer | 块索引

response.doubao\_app\_call\_search.completed.block\_index

所属内容块的索引。



summary string | 搜索摘要

response.doubao\_app\_call\_search.completed.summary

搜索结果的摘要。





## 工具调用（MCP）

### response.mcp\_approval\_request

当 MCP 工具调用需要用户审批时触发的事件。

function\_mcp\_approval\_request object | 审批请求

response.mcp\_approval\_request.function\_mcp\_approval\_request

需要用户审批的 MCP 工具调用请求。

arguments string | 调用参数

response.mcp\_approval\_request.function\_mcp\_approval\_request.arguments

工具调用的参数 JSON 字符串。



name string | 工具名称

response.mcp\_approval\_request.function\_mcp\_approval\_request.name

要调用的工具名称。



server\_label string | MCP 服务器标签

response.mcp\_approval\_request.function\_mcp\_approval\_request.server\_label

发起请求的 MCP 服务器的标签。



type string | 项类型

response.mcp\_approval\_request.function\_mcp\_approval\_request.type

项的类型标识符，用于区分不同类型的输出项。

取值固定为 mcp\_approval\_request。



id string | 请求 ID

response.mcp\_approval\_request.function\_mcp\_approval\_request.id

审批请求的唯一标识。





output\_index integer | 输出项索引

response.mcp\_approval\_request.output\_index

审批请求所属输出项的索引。



sequence\_number integer | 序列号

response.mcp\_approval\_request.sequence\_number

事件的序列号。



type string | 事件类型

response.mcp\_approval\_request.type

事件的类型，总是 response.mcp\_approval\_request





### response.mcp\_call.in\_progress

当 MCP 工具调用进行中时触发的事件。

item\_id string | 调用项 ID

response.mcp\_call.in\_progress.item\_id

正在处理的 MCP 工具调用项的唯一标识。



output\_index integer | 输出项索引

response.mcp\_call.in\_progress.output\_index

MCP 调用所在输出项数组中的索引。



sequence\_number integer | 序列号

response.mcp\_call.in\_progress.sequence\_number

事件的序列号。



type string | 事件类型

response.mcp\_call.in\_progress.type

事件的类型，总是 response.mcp\_call.in\_progress





### response.mcp\_call.completed

当 MCP 工具调用完成时触发的事件。

item\_id string | 调用项 ID

response.mcp\_call.completed.item\_id

已完成的 MCP 工具调用项的 ID。



output\_index integer | 输出项索引

response.mcp\_call.completed.output\_index

已完成的输出项的索引。



sequence\_number integer | 序列号

response.mcp\_call.completed.sequence\_number

事件的序列号。



type string | 事件类型

response.mcp\_call.completed.type

事件的类型，总是 response.mcp\_call.completed





### response.mcp\_call.failed

当 MCP 工具调用失败时触发的事件。

item\_id string | 调用项 ID

response.mcp\_call.failed.item\_id

失败的 MCP 工具调用项的 ID。



output\_index integer | 输出项索引

response.mcp\_call.failed.output\_index

失败的输出项的索引。



sequence\_number integer | 序列号

response.mcp\_call.failed.sequence\_number

事件的序列号。



type string | 事件类型

response.mcp\_call.failed.type

事件的类型，总是 response.mcp\_call.failed





### response.mcp\_call\_arguments.delta

当 MCP 工具调用参数片段新增时触发的事件。

delta string | 参数增量

response.mcp\_call\_arguments.delta.delta

本次新增的 MCP 工具调用参数 JSON 字符串片段。



item\_id string | 调用项 ID

response.mcp\_call\_arguments.delta.item\_id

正在处理的 MCP 工具调用项的唯一标识。



output\_index integer | 输出项索引

response.mcp\_call\_arguments.delta.output\_index

MCP 调用所在输出项数组中的索引。



sequence\_number integer | 序列号

response.mcp\_call\_arguments.delta.sequence\_number

事件的序列号。



type string | 事件类型

response.mcp\_call\_arguments.delta.type

事件的类型，总是 response.mcp\_call\_arguments.delta





### response.mcp\_call\_arguments.done

当 MCP 工具调用参数完成时触发的事件。

arguments string | 调用参数

response.mcp\_call\_arguments.done.arguments

MCP 工具调用的完整参数 JSON 字符串。



item\_id string | 调用项 ID

response.mcp\_call\_arguments.done.item\_id

正在处理的 MCP 工具调用项的唯一标识。



output\_index integer | 输出项索引

response.mcp\_call\_arguments.done.output\_index

MCP 调用所在输出项数组中的索引。



sequence\_number integer | 序列号

response.mcp\_call\_arguments.done.sequence\_number

事件的序列号。



type string | 事件类型

response.mcp\_call\_arguments.done.type

事件的类型，总是 response.mcp\_call\_arguments.done





### response.mcp\_list\_tools.in\_progress

当 MCP 工具列表查询进行中时触发的事件。

item\_id string | 调用项 ID

response.mcp\_list\_tools.in\_progress.item\_id

正在处理的 MCP 工具列表项的 ID。



output\_index integer | 输出项索引

response.mcp\_list\_tools.in\_progress.output\_index

正在处理的输出项的索引。



sequence\_number integer | 序列号

response.mcp\_list\_tools.in\_progress.sequence\_number

事件的序列号。



type string | 事件类型

response.mcp\_list\_tools.in\_progress.type

事件的类型，总是 response.mcp\_list\_tools.in\_progress





### response.mcp\_list\_tools.completed

当 MCP 工具列表查询完成时触发的事件。

item\_id string | 调用项 ID

response.mcp\_list\_tools.completed.item\_id

已产出该输出的 MCP 工具列表项的 ID。



output\_index integer | 输出项索引

response.mcp\_list\_tools.completed.output\_index

已处理的输出项的索引。



sequence\_number integer | 序列号

response.mcp\_list\_tools.completed.sequence\_number

事件的序列号。



type string | 事件类型

response.mcp\_list\_tools.completed.type

事件的类型，总是 response.mcp\_list\_tools.completed





### response.mcp\_list\_tools.failed

当 MCP 工具列表查询失败时触发的事件。

item\_id string | 调用项 ID

response.mcp\_list\_tools.failed.item\_id

失败的 MCP 工具列表项的 ID。



output\_index integer | 输出项索引

response.mcp\_list\_tools.failed.output\_index

失败的输出项的索引。



sequence\_number integer | 序列号

response.mcp\_list\_tools.failed.sequence\_number

事件的序列号。



type string | 事件类型

response.mcp\_list\_tools.failed.type

事件的类型，总是 response.mcp\_list\_tools.failed
