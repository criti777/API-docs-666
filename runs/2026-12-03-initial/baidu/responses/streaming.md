# 流式响应

更新时间：2026-11-11

POST

https://qianfan.baidubce.com/v2/responses

[创建模型响应](https://cloud.baidu.com/doc/qianfan-api/s/vmhejnuy8)并将`stream`参数设置为`true`时，服务器会在生成响应的过程中，实时向客户端推送事件。本文为服务器推送的各类事件。

## 请求参数

Headers 参数

除公共头域外，无其它特殊头域

## 示例代码

请求示例

复制

```
curl -X POST "https://qianfan.baidubce.com/v2/responses" \
-H "Host: qianfan.baidubce.com" \
-H "Authorization: Bearer <您的API Key>" \
-H "Content-Type: application/json" \
-d '{
    "model": "qwen3-14b",
    "input": [
        {
            "role": "user",
            "content": "机票选择页面中，如何选择该航班不同价格的机票？"
        }
    ],
    "stream": true
}'
```

## 返回响应

Headers 参数

除公共头域外，还包含以下特殊头域

X-Ratelimit-Limit-Requests
integer

一分钟内允许的最大请求次数

可选

X-Ratelimit-Limit-Input-Tokens
integer

一分钟内允许的最大输入tokens消耗

可选

X-Ratelimit-Limit-Output-Tokens
integer

一分钟内允许的最大输出tokens消耗

可选

X-Ratelimit-Remaining-Requests
integer

达到RPM速率限制前，剩余可发送的请求数配额，如果配额用完，将会在0-60s后刷新

可选

X-Ratelimit-Remaining-Input-Tokens
integer

达到TPM速率限制前，剩余可消耗的输入tokens数配额，如果配额用完，将会在0-60s后刷新

可选

X-Ratelimit-Remaining-Output-Tokens
integer

达到TPM速率限制前，剩余可消耗的输出tokens数配额，如果配额用完，将会在0-60s后刷新

可选

返回参数

response.created
object {3}

创建响应时发送的事件

可选

显示子属性
隐藏子属性

type
string

事件类型，值为：response.created

必选

sequence\_number
integer

事件序列号

必选

response
object {0}

创建状态的响应，与非流式调用参数返回一致，参见[The response object](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk)

必选

显示子属性
隐藏子属性

暂无参数

response.in\_progress
object {3}

响应正在进行时触发

可选

显示子属性
隐藏子属性

type
string

事件类型，值为：response.in\_progress

必选

sequence\_number
integer

事件序列号

必选

response
object {0}

进行中状态的响应，与非流式调用参数返回一致，参见[The response object](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk)

必选

显示子属性
隐藏子属性

暂无参数

response.completed
object {3}

响应完成时触发

可选

显示子属性
隐藏子属性

type
string

事件类型，值为：response.completed

必选

sequence\_number
integer

事件序列号

必选

response
object {0}

已完成状态的响应，与非流式调用参数返回一致，参见[The response object](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk)

必选

显示子属性
隐藏子属性

暂无参数

response.failed
object {3}

响应失败时触发

可选

显示子属性
隐藏子属性

type
string

事件类型，值为：response.failed

必选

sequence\_number
integer

事件的序列号

必选

response
object {0}

失败状态的响应，与非流式调用参数返回一致，参见[The response object](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk)

必选

显示子属性
隐藏子属性

暂无参数

response.incomplete
object {3}

响应以未完成状态结束时触发

可选

显示子属性
隐藏子属性

type
string

事件类型，值为：response.incomplete

必选

sequence\_number
string

事件的序列号

必选

response
object {0}

未完成状态的响应，与非流式调用参数返回一致，参见[The response object](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk)

必选

显示子属性
隐藏子属性

暂无参数

response.output\_item.added
object {4}

添加新的输出项时触发

可选

显示子属性
隐藏子属性

type
string

事件类型，值为：response.output\_item.added

必选

sequence\_number
integer

事件的序列号

必选

output\_index
integer

被添加的输出项索引

必选

item
anyOf {6}

可选择符合一个或多个

模型输出内容，支持按需返回下列多种类型对象

必选

显示子属性
隐藏子属性

item
object {5}

Output Message

显示子属性
隐藏子属性

id
string

输出消息的唯一ID

可选

role
string

输出消息的角色，固定值为：assistant

必选

status
string

消息输入的状态，支持：in\_progress、completed、incomplete

可选

type
string

输出消息类型，固定值为：message

必选

content
array

输出消息的内容

必选

显示子属性
隐藏子属性

items
object {3}

显示子属性
隐藏子属性

text
string

模型生成的文本输出

必选

type
string

输出文本的类型，值为：output\_text

必选

annotations
array

附注信息

可选

显示子属性
隐藏子属性

items
object {5}

显示子属性
隐藏子属性

type
string

文本引用的类型，值为：doc\_citation

可选

chunk\_id
string

片段ID

可选

content
string

文本

可选

document\_id
string

文档ID

可选

document\_name
string

文档名称

可选

item
object {6}

Function Tool Call

显示子属性
隐藏子属性

arguments
string

传递给函数参数的JSON字符串

必选

call\_id
string

模型生成的函数工具调用的唯一ID

必选

name
string

待运行的函数名称

必选

type
string

函数工具调用类型，固定值为：function\_call

必选

id
string

函数工具调用的唯一ID

可选

status
string

项目状态，支持：in\_progress、completed、incomplete

可选

item
object {5}

Function Tool Call Output

显示子属性
隐藏子属性

call\_id
string

模型生成的函数工具调用的唯一ID

必选

output
string

函数工具调用输出的JSON字符串

必选

type
string

函数工具调用输出类型，值为：function\_call\_output

必选

id
string

函数工具调用输出的唯一ID

可选

status
string

项目状态，支持：in\_progress、completed、incomplete

可选

item
object {4}

Reasoning

显示子属性
隐藏子属性

id
string

推理内容的唯一标识符

可选

content
array

输出消息的内容

必选

显示子属性
隐藏子属性

items
object {2}

显示子属性
隐藏子属性

text
string

模型生成的推理内容输出

必选

type
string

输出文本的类型，固定值为：reasoning\_text

必选

type
string

对象类型，固定值为：reasoning

必选

status
string

项目状态，支持：in\_progress、completed、incomplete

可选

item
object {3}

knowledge\_search\_call

显示子属性
隐藏子属性

type
string

固定值为：knowledge\_search\_call

必选

id
string

本次请求的唯一标识

可选

status
string

项目状态，支持：in\_progress、completed、incomplete

可选

item
object {4}

Input Message

显示子属性
隐藏子属性

role
string

消息输入的角色，支持 user、system、developer

必选

type
string

消息输入类型，固定值为 message

可选

status
string

项目状态，支持 in\_progress、completed、incomplete，通过API返回时填充

可选

content
array

包含不同内容类型的模型输入项列表

必选

显示子属性
隐藏子属性

items
object {2}

Input text

显示子属性
隐藏子属性

text
string

模型输入的文本

必选

type
string

输入项的类型，固定值为：input\_text

必选

response.output\_item.done
object {4}

输出项已完成时触发

可选

显示子属性
隐藏子属性

type
string

事件类型，值为：response.output\_item.done

必选

sequence\_number
integer

事件的序列号

必选

output\_index
string

被添加的输出项索引

必选

item
anyOf {6}

可选择符合一个或多个

已完成的输出项，支持按需返回下列多种类型对象

必选

显示子属性
隐藏子属性

item
object {5}

Output Message

显示子属性
隐藏子属性

id
string

输出消息的唯一ID

可选

role
string

输出消息的角色，固定值为：assistant

必选

status
string

消息输入的状态，支持：in\_progress、completed、incomplete

可选

type
string

输出消息类型，固定值为：message

必选

content
array

输出消息的内容

必选

显示子属性
隐藏子属性

items
object {3}

显示子属性
隐藏子属性

text
string

模型生成的文本输出

必选

type
string

输出文本的类型，值为：output\_text

必选

annotations
array

附注信息

可选

显示子属性
隐藏子属性

items
object {5}

显示子属性
隐藏子属性

type
string

固定值为：doc\_citation

可选

chunk\_id
string

片段ID

可选

content
string

文本

可选

document\_id
string

文档ID

可选

document\_name
string

文档名称

可选

item
object {6}

Function Tool Call

显示子属性
隐藏子属性

arguments
string

传递给函数的参数的JSON字符串

必选

call\_id
string

模型生成的函数工具调用的唯一ID

必选

name
string

待运行的函数名称

必选

type
string

函数工具调用类型，值为：function\_call

必选

id
string

函数工具调用的唯一ID

可选

status
string

项目状态，支持：in\_progress、completed、incomplete

可选

item
object {5}

Function Tool Call Output

显示子属性
隐藏子属性

call\_id
string

模型生成的函数工具调用的唯一ID

必选

output
string

函数工具调用输出的JSON字符串

必选

type
string

函数工具调用输出类型，值为 function\_call\_output

必选

id
string

函数工具调用输出的唯一ID

可选

status
string

项目状态，支持in\_progress、completed、incomplete

可选

item
object {4}

Reasoning

显示子属性
隐藏子属性

id
string

推理内容的唯一标识符

可选

content
array

输出消息的内容

必选

显示子属性
隐藏子属性

items
object {2}

显示子属性
隐藏子属性

text
string

模型生成的文本输出

必选

type
string

输出文本的类型，固定值为：reasoning\_text

必选

type
string

对象类型，值为：reasoning

必选

status
string

项目状态，支持：in\_progress、completed、incomplete

可选

item
object {3}

knowledge\_search\_call

显示子属性
隐藏子属性

type
string

固定值为：knowledge\_search\_call

必选

id
string

本次请求的唯一标识

可选

status
string

项目状态，支持 in\_progress、completed、incomplete

可选

item
object {4}

Input Message

显示子属性
隐藏子属性

role
string

消息输入的角色，支持 user、system、developer

必选

type
string

消息输入类型，固定值为 message

可选

status
string

项目状态，支持 in\_progress、completed、incomplete，通过API返回时填充

可选

content
array

包含不同内容类型的模型输入项列表

必选

显示子属性
隐藏子属性

items
object {2}

Input text

显示子属性
隐藏子属性

text
string

模型输入的文本

必选

type
string

输入项的类型，固定值为：input\_text

必选

response.content\_part.added
object {6}

添加新内容时触发

可选

显示子属性
隐藏子属性

type
string

事件类型，值为：response.content\_part.added

必选

sequence\_number
integer

事件的序列号

必选

content\_index
integer

内容部分的索引

必选

item\_id
string

内容部分被添加到输出项的ID

必选

output\_index
integer

内容部分被添加到输出项的索引

必选

part
oneOf {2}

多选一且必需“只能”符合其中一个

添加的内容部分

可选

显示子属性
隐藏子属性

part
object {3}

Output text

显示子属性
隐藏子属性

type
string

输出文本的类型，值为：output\_text

必选

text
string

模型输出的文本内容

必选

annotations
array

文本输出的注释信息

可选

显示子属性
隐藏子属性

items
object {5}

显示子属性
隐藏子属性

type
string

文本引用类型，值为：doc\_citation

可选

chunk\_id
string

片段ID

可选

content
string

文本

可选

document\_id
string

文件ID

可选

document\_name
string

文件名称

可选

part
object {2}

Reasoning text

显示子属性
隐藏子属性

type
string

推理文本的类型，值为：reasoning\_text

必选

text
string

模型的推理文本内容

必选

response.content\_part.done
object {6}

内容完成时触发

可选

显示子属性
隐藏子属性

type
string

事件类型，值为：response.content\_part.done

必选

sequence\_number
integer

事件的序列号

必选

content\_index
integer

内容部分的索引

必选

item\_id
string

内容部分被添加到输出项的ID

必选

output\_index
integer

内容部分被添加到输出项的索引

必选

part
oneOf {2}

多选一且必需“只能”符合其中一个

添加的内容部分

可选

显示子属性
隐藏子属性

part
object {3}

Output text

显示子属性
隐藏子属性

type
string

输出文本的类型，值为：output\_text

必选

text
string

模型输出的文本内容

必选

annotations
array

文本输出的注释信息

可选

显示子属性
隐藏子属性

items
object {5}

显示子属性
隐藏子属性

type
string

文本引用类型，值为：doc\_citation

可选

chunk\_id
string

片段ID

可选

content
string

文本

可选

document\_id
string

文件ID

可选

document\_name
string

文件名称

可选

part
object {2}

Reasoning text

显示子属性
隐藏子属性

type
string

推理文本的类型，值为：reasoning\_text

必选

text
string

模型的推理文本内容

必选

response.output\_text.delta
object {6}

有新增文本片段时触发

可选

显示子属性
隐藏子属性

content\_index
integer

增量文本所属内容块的索引

必选

delta
string

新增的文本片段内容

必选

item\_id
string

增量文本所属输出项的唯一ID

必选

output\_index
integer

增量文本所属输出项的列表索引

必选

sequence\_number
integer

事件的序列号

必选

type
string

事件的类型，值为：response.output\_text.delta

必选

response.output\_text.done
object {6}

文本内容完成时触发

可选

显示子属性
隐藏子属性

content\_index
integer

文本内容所属内容块的索引

必选

item\_id
string

文本内容所属输出项的唯一ID

必选

output\_index
integer

文本内容所属输出项的列表索引

必选

sequence\_number
integer

事件的序列号

必选

text
string

完成的文本内容

必选

type
string

事件的类型，值为：response.output\_text.done

必选

response.output\_text.annotation.added
object {6}

有附注消息时触发

可选

显示子属性
隐藏子属性

content\_index
integer

增量文本所属内容块的索引

必选

annotation
object {5}

附注消息

必选

显示子属性
隐藏子属性

type
string

文件引用的类型，值为：doc\_citation

必选

chunk\_id
string

片段ID

必选

content
string

文本

必选

document\_id
string

文件ID

必选

document\_name
string

文件名称

必选

item\_id
string

增量文本所属输出项的唯一ID

必选

output\_index
integer

增量文本所属输出项的列表索引

必选

sequence\_number
integer

事件的序列号

必选

type
string

事件的类型，值为：response.output\_text.annotation.added

必选

response.function\_call\_arguments.delta
object {5}

部分函数调用参数变化时触发

可选

显示子属性
隐藏子属性

delta
string

本次新增的函数调用参数增量片段

必选

item\_id
string

所属输出项的唯一ID

必选

output\_index
integer

所属输出项的列表索引

必选

sequence\_number
integer

事件的序列号

必选

type
string

事件的类型，值为：response.function\_call\_arguments.delta

必选

response.function\_call\_arguments.done
object {5}

参数文本最终确定时触发

可选

显示子属性
隐藏子属性

arguments
string

函数调用的参数

必选

item\_id
string

所属输出项的唯一ID

必选

output\_index
integer

所属输出项的列表索引

必选

sequence\_number
integer

事件的序列号

必选

type
string

事件的类型，值为：response.function\_call\_arguments.done

必选

response.reasoning\_text.delta
object {6}

推理文本有更新时触发

可选

显示子属性
隐藏子属性

content\_index
integer

增量文本所属内容块的索引

必选

delta
string

新增的文本片段内容

必选

item\_id
string

增量文本所属输出项的唯一ID

必选

output\_index
integer

增量文本所属输出项的列表索引

必选

sequence\_number
integer

事件的序列号

必选

type
string

事件的类型，值为：response.reasoning\_text.delta

必选

response.reasoning\_text.done
object {6}

某个推理文本完成时触发

可选

显示子属性
隐藏子属性

content\_index
integer

文本内容所属内容块的索引

必选

item\_id
string

文本内容所属输出项的唯一ID

必选

output\_index
integer

文本内容所属输出项的列表索引

必选

sequence\_number
integer

事件的序列号

必选

text
string

完成的文本内容

必选

type
string

事件的类型，值为：response.reasoning\_text.done

必选

response.knowledge\_search\_call.in\_progress
object {3}

知识库工具处理中时触发

可选

显示子属性
隐藏子属性

item\_id
string

所属输出项的唯一ID

必选

sequence\_number
integer

事件的序列号

必选

type
string

事件的类型，值为：response.knowledge\_search\_call.in\_progress

必选

response.knowledge\_search\_call.searching
object {3}

知识库检索中触发

可选

显示子属性
隐藏子属性

item\_id
string

所属输出项的唯一ID

必选

sequence\_number
integer

事件的序列号

必选

type
string

事件的类型，值为：response.knowledge\_search\_call.searching

必选

response.knowledge\_search\_call.completed
object {3}

知识库检索完成触发

可选

显示子属性
隐藏子属性

item\_id
string

所属输出项的唯一ID

必选

sequence\_number
integer

事件的序列号

必选

type
string

事件的类型，值为：response.knowledge\_search\_call.completed

必选

error
object {5}

发生错误时触发

可选

显示子属性
隐藏子属性

code
string

错误码，某些情况下，此值可能为null

必选

message
string

错误原因

必选

param
string

错误参数，某些情况下，此值可能为null

必选

sequence\_number
integer

事件的序列号

必选

type
string

事件的类型，值为：error

必选

response.created

response.in\_progress

response.output\_item.added

response.content\_part.added

response.output\_text.delta

response.content\_part.done

response.output\_item.done

response.completed

JSON

复制

```
{
    "type": "response.created",
    "sequence_number": 0,
    "response": {
        "id": "as-5gs9p9w5jz",
        "object": "response",
        "created_at": 1762848343,
        "status": "created",
        "incomplete_details": null,
        "error": null,
        "model": "qwen3-14b",
        "instructions": "",
        "metadata": null,
        "temperature": null,
        "top_p": null
    }
}
```

JSON

复制

```
{
    "type": "response.in_progress",
    "sequence_number": 1,
    "response": {
        "id": "as-5gs9p9w5jz",
        "object": "response",
        "created_at": 1762848343,
        "status": "in_progress",
        "incomplete_details": null,
        "error": null,
        "model": "qwen3-14b",
        "instructions": "",
        "metadata": null,
        "temperature": null,
        "top_p": null
    }
}
```

JSON

复制

```
{
    "type": "response.output_item.added",
    "sequence_number": 2,
    "output_index": 0,
    "item": {
        "type": "message",
        "id": "msg-as-5gs9p9w5jz",
        "status": "in_progress",
        "role": "assistant"
    }
}
```

JSON

复制

```
{
    "type": "response.content_part.added",
    "sequence_number": 3,
    "item_id": "msg-as-5gs9p9w5jz",
    "output_index": 0,
    "content_index": 0,
    "part": {
        "type": "output_text",
        "text": ""
    }
}
```

JSON

复制

```
{
    "type": "response.output_text.delta",
    "sequence_number": 6,
    "item_id": "rsn-as-5gs9p9w5jz",
    "output_index": 0,
    "content_index": 0,
    "delta": "选择"
}
```

JSON

复制

```
{
    "type": "response.content_part.done",
    "sequence_number": 886,
    "item_id": "rsn-as-5gs9p9w5jz",
    "output_index": 0,
    "content_index": 0,
    "part": {
        "type": "output_text",
        "text": "在机票选择页面中，选择不同价格的机票通常取决于你对价格、时间、服务、舱位等级（如经济舱、商务舱、头等舱）以及附加服务（如行李额、餐食、座位选择）的需求。以下是一些常见的选择策略和步骤，帮助你在机票选择页面中做出更明智的决定：\n\n---\n\n## 一、了解不同价格机票的差异\n\n在机票选择页面上，不同价格的机票通常代表以下几种差异：\n\n1. **舱位等级**：\n   - **经济舱**（最常见，价格最低）\n   - **商务舱**（更舒适，价格较高）\n   - **头等舱**（最豪华，价格最高）\n\n2. **舱位等级中的不同舱位**：\n   - 同一舱位等级下，可能有不同的舱位代码（如 Y、B、M 等），不同舱位可能有不同的服务和价格。\n\n3. **附加服务**：\n   - 行李额（免费行李额或需付费）\n   - 选座服务（是否可以提前选座）\n   - 餐食（是否提供餐食）\n   - 优先登机\n   - 退改签政策（是否灵活）\n\n4. **航班时间**：\n   - 不同价格可能对应不同的起飞或到达时间（如早班机、午班机、晚班机）\n\n5. **是否包含税费和燃油附加费**：\n   - 有些机票价格可能只显示基础票价，而税费和燃油附加费是额外计算的。\n\n---\n\n## 二、如何选择不同价格的机票\n\n### 1. **明确你的需求和预算**\n- 如果你预算有限，选择价格最低的经济舱机票。\n- 如果你追求舒适度和体验，可以考虑商务舱或头等舱。\n- 如果你有时间限制，可以考虑价格稍高但时间更合适的航班。\n\n### 2. **查看舱位等级和附加服务**\n- 在机票选择页面中，通常会有“舱位等级”或“服务详情”选项，点击后可以查看该机票包含的服务内容。\n- 注意是否有“免费行李额”、“选座”、“优先登机”等服务。\n\n### 3. **比较不同舱位的价格和内容**\n- 有些平台会列出多个舱位选项（如“经济舱标准舱位”、“经济舱舒适舱位”等），你可以逐一查看其价格和服务差异。\n\n### 4. **注意退改签政策**\n- 价格较低的机票可能有更严格的退改签政策（如不能退改、手续费高）。\n- 如果你可能需要改签或退票，建议选择政策更灵活的机票。\n\n### 5. **查看税费和燃油附加费**\n- 有些机票价格只显示基础票价，税费和燃油附加费是额外计算的，注意总价格是否包含这些费用。\n\n---\n\n## 三、常见机票价格差异示例\n\n| 舱位等级 | 价格 | 附加服务 | 适合人群 |\n|----------|------|----------|----------|\n| 经济舱（标准舱位） | 最低 | 无额外服务 | 预算有限，不介意服务 |\n| 经济舱（舒适舱位） | 中等 | 免费行李额、选座、优先登机 | 想要更好服务但预算有限 |\n| 商务舱 | 较高 | 更宽敞座位、餐食、行李额、选座 | 追求舒适度 |\n| 头等舱 | 最高 | 最佳服务、私人空间、专属餐食 | 想要奢华体验 |\n\n---\n\n## 四、小贴士\n\n- **提前预订**：通常提前预订可以享受更低价格。\n- **关注促销活动**：航空公司或平台常有促销活动，可以节省不少费用。\n- **使用比价工具**：如Google Flights、Skyscanner、Hopper等，可以帮助你找到性价比高的机票。\n- **关注航空公司官网**：有时官网价格更优惠，且退改签政策更灵活。\n\n---\n\n如果你能提供具体的机票选择页面截图或链接（如携程、飞猪、Skyscanner、Expedia等），我可以更具体地指导你如何选择。欢迎继续提问！"
    }
}
```

JSON

复制

```
{
    "type": "response.output_item.done",
    "sequence_number": 887,
    "output_index": 0,
    "item": {
        "type": "message",
        "id": "msg-as-5gs9p9w5jz",
        "status": "completed",
        "role": "assistant",
        "content": [
            {
                "type": "output_text",
                "text": "在机票选择页面中，选择不同价格的机票通常取决于你对价格、时间、服务、舱位等级（如经济舱、商务舱、头等舱）以及附加服务（如行李额、餐食、座位选择）的需求。以下是一些常见的选择策略和步骤，帮助你在机票选择页面中做出更明智的决定：\n\n---\n\n## 一、了解不同价格机票的差异\n\n在机票选择页面上，不同价格的机票通常代表以下几种差异：\n\n1. **舱位等级**：\n   - **经济舱**（最常见，价格最低）\n   - **商务舱**（更舒适，价格较高）\n   - **头等舱**（最豪华，价格最高）\n\n2. **舱位等级中的不同舱位**：\n   - 同一舱位等级下，可能有不同的舱位代码（如 Y、B、M 等），不同舱位可能有不同的服务和价格。\n\n3. **附加服务**：\n   - 行李额（免费行李额或需付费）\n   - 选座服务（是否可以提前选座）\n   - 餐食（是否提供餐食）\n   - 优先登机\n   - 退改签政策（是否灵活）\n\n4. **航班时间**：\n   - 不同价格可能对应不同的起飞或到达时间（如早班机、午班机、晚班机）\n\n5. **是否包含税费和燃油附加费**：\n   - 有些机票价格可能只显示基础票价，而税费和燃油附加费是额外计算的。\n\n---\n\n## 二、如何选择不同价格的机票\n\n### 1. **明确你的需求和预算**\n- 如果你预算有限，选择价格最低的经济舱机票。\n- 如果你追求舒适度和体验，可以考虑商务舱或头等舱。\n- 如果你有时间限制，可以考虑价格稍高但时间更合适的航班。\n\n### 2. **查看舱位等级和附加服务**\n- 在机票选择页面中，通常会有“舱位等级”或“服务详情”选项，点击后可以查看该机票包含的服务内容。\n- 注意是否有“免费行李额”、“选座”、“优先登机”等服务。\n\n### 3. **比较不同舱位的价格和内容**\n- 有些平台会列出多个舱位选项（如“经济舱标准舱位”、“经济舱舒适舱位”等），你可以逐一查看其价格和服务差异。\n\n### 4. **注意退改签政策**\n- 价格较低的机票可能有更严格的退改签政策（如不能退改、手续费高）。\n- 如果你可能需要改签或退票，建议选择政策更灵活的机票。\n\n### 5. **查看税费和燃油附加费**\n- 有些机票价格只显示基础票价，税费和燃油附加费是额外计算的，注意总价格是否包含这些费用。\n\n---\n\n## 三、常见机票价格差异示例\n\n| 舱位等级 | 价格 | 附加服务 | 适合人群 |\n|----------|------|----------|----------|\n| 经济舱（标准舱位） | 最低 | 无额外服务 | 预算有限，不介意服务 |\n| 经济舱（舒适舱位） | 中等 | 免费行李额、选座、优先登机 | 想要更好服务但预算有限 |\n| 商务舱 | 较高 | 更宽敞座位、餐食、行李额、选座 | 追求舒适度 |\n| 头等舱 | 最高 | 最佳服务、私人空间、专属餐食 | 想要奢华体验 |\n\n---\n\n## 四、小贴士\n\n- **提前预订**：通常提前预订可以享受更低价格。\n- **关注促销活动**：航空公司或平台常有促销活动，可以节省不少费用。\n- **使用比价工具**：如Google Flights、Skyscanner、Hopper等，可以帮助你找到性价比高的机票。\n- **关注航空公司官网**：有时官网价格更优惠，且退改签政策更灵活。\n\n---\n\n如果你能提供具体的机票选择页面截图或链接（如携程、飞猪、Skyscanner、Expedia等），我可以更具体地指导你如何选择。欢迎继续提问！"
            }
        ]
    }
}
```

JSON

复制

```
{
    "type": "response.completed",
    "sequence_number": 888,
    "response": {
        "id": "as-5gs9p9w5jz",
        "object": "response",
        "created_at": 1762848378,
        "status": "completed",
        "incomplete_details": null,
        "error": null,
        "model": "qwen3-14b",
        "instructions": "",
        "metadata": null,
        "temperature": null,
        "top_p": null,
        "usage": {
            "input_tokens": 26,
            "output_tokens": 903,
            "output_tokens_details": {
                "reasoning_tokens": 0
            },
            "total_tokens": 929
        },
        "output": [
            {
                "type": "message",
                "id": "msg-as-5gs9p9w5jz",
                "status": "completed",
                "role": "assistant",
                "content": [
                    {
                        "type": "output_text",
                        "text": "在机票选择页面中，选择不同价格的机票通常取决于你对价格、时间、服务、舱位等级（如经济舱、商务舱、头等舱）以及附加服务（如行李额、餐食、座位选择）的需求。以下是一些常见的选择策略和步骤，帮助你在机票选择页面中做出更明智的决定：\n\n---\n\n## 一、了解不同价格机票的差异\n\n在机票选择页面上，不同价格的机票通常代表以下几种差异：\n\n1. **舱位等级**：\n   - **经济舱**（最常见，价格最低）\n   - **商务舱**（更舒适，价格较高）\n   - **头等舱**（最豪华，价格最高）\n\n2. **舱位等级中的不同舱位**：\n   - 同一舱位等级下，可能有不同的舱位代码（如 Y、B、M 等），不同舱位可能有不同的服务和价格。\n\n3. **附加服务**：\n   - 行李额（免费行李额或需付费）\n   - 选座服务（是否可以提前选座）\n   - 餐食（是否提供餐食）\n   - 优先登机\n   - 退改签政策（是否灵活）\n\n4. **航班时间**：\n   - 不同价格可能对应不同的起飞或到达时间（如早班机、午班机、晚班机）\n\n5. **是否包含税费和燃油附加费**：\n   - 有些机票价格可能只显示基础票价，而税费和燃油附加费是额外计算的。\n\n---\n\n## 二、如何选择不同价格的机票\n\n### 1. **明确你的需求和预算**\n- 如果你预算有限，选择价格最低的经济舱机票。\n- 如果你追求舒适度和体验，可以考虑商务舱或头等舱。\n- 如果你有时间限制，可以考虑价格稍高但时间更合适的航班。\n\n### 2. **查看舱位等级和附加服务**\n- 在机票选择页面中，通常会有“舱位等级”或“服务详情”选项，点击后可以查看该机票包含的服务内容。\n- 注意是否有“免费行李额”、“选座”、“优先登机”等服务。\n\n### 3. **比较不同舱位的价格和内容**\n- 有些平台会列出多个舱位选项（如“经济舱标准舱位”、“经济舱舒适舱位”等），你可以逐一查看其价格和服务差异。\n\n### 4. **注意退改签政策**\n- 价格较低的机票可能有更严格的退改签政策（如不能退改、手续费高）。\n- 如果你可能需要改签或退票，建议选择政策更灵活的机票。\n\n### 5. **查看税费和燃油附加费**\n- 有些机票价格只显示基础票价，税费和燃油附加费是额外计算的，注意总价格是否包含这些费用。\n\n---\n\n## 三、常见机票价格差异示例\n\n| 舱位等级 | 价格 | 附加服务 | 适合人群 |\n|----------|------|----------|----------|\n| 经济舱（标准舱位） | 最低 | 无额外服务 | 预算有限，不介意服务 |\n| 经济舱（舒适舱位） | 中等 | 免费行李额、选座、优先登机 | 想要更好服务但预算有限 |\n| 商务舱 | 较高 | 更宽敞座位、餐食、行李额、选座 | 追求舒适度 |\n| 头等舱 | 最高 | 最佳服务、私人空间、专属餐食 | 想要奢华体验 |\n\n---\n\n## 四、小贴士\n\n- **提前预订**：通常提前预订可以享受更低价格。\n- **关注促销活动**：航空公司或平台常有促销活动，可以节省不少费用。\n- **使用比价工具**：如Google Flights、Skyscanner、Hopper等，可以帮助你找到性价比高的机票。\n- **关注航空公司官网**：有时官网价格更优惠，且退改签政策更灵活。\n\n---\n\n如果你能提供具体的机票选择页面截图或链接（如携程、飞猪、Skyscanner、Expedia等），我可以更具体地指导你如何选择。欢迎继续提问！"
                    }
                ]
            }
        ]
    }
}
```

## 错误码

如果请求错误，服务器返回的JSON文本包含以下参数。

| 名称 | 描述 |
| --- | --- |
| code | 错误码 |
| message | 错误描述信息，帮助理解和解决发生的错误 |
| type | 错误类型 |

更多相关错误码，请查看[模型错误码说明](https://cloud.baidu.com/doc/qianfan-api/s/Om9b4yj3w)。

评价此篇文章

有帮助没帮助
