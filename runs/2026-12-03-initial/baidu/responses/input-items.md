# 获取响应上下文

更新时间：2026-11-11

GET

https://qianfan.baidubce.com/v2/responses/{response\_id}/input\_items?after={after}&before={before}&limit={limit}&order={order}

获取某次模型响应对应的全部上下文信息。

## 权限说明

调用本文API，需使用API Key鉴权方式。使用API Key鉴权调用API流程，具体调用流程，请查看 [认证鉴权](https://cloud.baidu.com/doc/qianfan-api/s/ym9chdsy5)。

## 请求参数

Headers 参数

除公共头域外，无其它特殊头域

URL 参数

response\_id
string

响应的唯一标识符。

必选

Query 参数

after
string

返回该 ID 之后的输入项，例如，msg-abc123。

可选

before
string

返回该 ID 之前的输入项，例如，msg-abc456。

可选

limit
string

返回对象数量的限制，取值范围 1-100，默认为 20。

可选

order
string

返回输入项的顺序，默认为`desc`。

- `asc`：按照正序排列。
- `desc`：按照倒序排列。

可选

请求结构

复制

```
GET /v2/responses/{response_id}/input_items?after={after}&before={before}&limit={limit}&order={order} HTTP/1.1
Host: qianfan.baidubce.com
Authorization: Bearer <您的API Key>
Content-Type: application/json
```

## 示例代码

请求示例

复制

```
curl https://qianfan.baidubce.com/v2/responses/resp-abc123/input_items?after=msg-abc123&before=msg-abc456&limit=2&order=desc \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer <您的API Key>"
```

## 返回响应

Headers 参数

除公共头域外，无其它特殊头域

返回参数

object
string

资源对象类型，固定为`list`。

可选

data
object {1}

上下文元素列表，与[创建模型响应](https://cloud.baidu.com/doc/qianfan-api/s/vmhejnuy8)时的`input`（输入的元素列表）字段结构完全一致。如果请求中引用了`previous_response_id`，服务器也会返回`previous_response`包含的上下文。

可选

显示子属性
隐藏子属性

input
oneOf {2}

多选一且必需“只能”符合其中一个

发送给模型的文本、图像或文件输入，用于生成响应。

可选

显示子属性
隐藏子属性

input
string

输入给模型的文本类型信息，等同于使用`user`角色输入的文本信息。

input
array

输入给模型的信息元素，可以包括不同的信息类型。

显示子属性
隐藏子属性

items
anyOf {2}

可选择符合一个或多个

显示子属性
隐藏子属性

items
object {3}

Input Message

显示子属性
隐藏子属性

content
oneOf {2}

多选一且必需“只能”符合其中一个

输入到模型的文本、图像或音频，用于生成响应。也可以包含先前的`assistant`响应。

必选

显示子属性
隐藏子属性

content
string

输入给模型的文本类型信息，等同于使用`user`角色输入的文本信息。

content
array

包含一个或多个输入项的列表。

显示子属性
隐藏子属性

items
object {2}

显示子属性
隐藏子属性

text
string

输入给模型的文本类型信息。

必选

type
string

输入项的类型，固定值为：`input_text`。

必选

role
string

消息输入的角色，支持`user`、`assistant`、`system`、`developer`。

必选

type
string

消息输入类型，固定值为`message`。

可选

items
anyOf {6}

可选择符合一个或多个

item，支持按需选择下列多种类型对象。

显示子属性
隐藏子属性

anyOf-1
object {4}

Input Message

显示子属性
隐藏子属性

content
array

包含不同内容类型的模型输入项列表。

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

模型输入的文本。

必选

type
string

输入项的类型，固定值为：`input_text`。

必选

role
string

消息输入的角色，支持`user`、`system`、`developer`。

必选

type
string

消息输入类型，固定值为`message`。

可选

status
string

项目状态，支持：`in_progress`、`completed`、`incomplete`，通过API返回时填充。

可选

anyOf-1
object {5}

Output Message

显示子属性
隐藏子属性

content
array

输出消息的内容。

必选

显示子属性
隐藏子属性

items
object {3}

Output text

显示子属性
隐藏子属性

text
string

模型生成的文本输出。

可选

type
string

输出文本的类型，固定值为：`output_text`。

可选

annotations
array

附注信息。

可选

显示子属性
隐藏子属性

items
object {5}

Doc citation

显示子属性
隐藏子属性

type
string

固定值为：`output_text`。

可选

chunk\_id
string

片段ID。

可选

content
string

文本。

可选

document\_id
string

文档ID。

可选

document\_name
string

文档名称。

可选

id
string

输出消息的唯一ID。

可选

role
string

输出消息的角色，固定值为：`assistant`。

必选

status
string

消息输入的状态。支持：`in_progress`、`completed`、`incomplete`。

可选

type
string

输出消息类型，固定值为：`message`。

必选

anyOf-1
object {6}

Function Tool Call

显示子属性
隐藏子属性

arguments
string

传递给函数参数的JSON字符串。

必选

call\_id
string

模型生成的函数工具调用的唯一ID。

必选

name
string

要运行的函数名称。

必选

type
string

函数工具调用类型，固定值为：`function_call`。

必选

id
string

函数工具调用的唯一ID

可选

status
string

项目状态，支持：`in_progress`、`completed`、`incomplete`。

可选

anyOf-1
object {5}

Function Tool Call Output

显示子属性
隐藏子属性

call\_id
string

模型生成的函数工具调用的唯一ID。

必选

output
string

函数工具调用输出的JSON字符串。

必选

type
string

函数工具调用输出类型，固定值为：`function_call_output`。

必选

id
string

函数工具调用输出的唯一ID。

可选

status
string

项目状态，支持：`in_progress`、`completed`、`incomplete`。

可选

anyOf-1
object {4}

Reasoning

显示子属性
隐藏子属性

id
string

推理内容的唯一标识符。

可选

content
array

输出消息的内容。

必选

显示子属性
隐藏子属性

items
object {2}

reasoning text

显示子属性
隐藏子属性

text
string

模型生成的推理内容输出。

可选

type
string

输出文本的类型，固定值为：`reasoning_text`。

可选

type
string

对象类型，固定值为：`reasoning`。

必选

status
string

项目状态，支持：`in_progress`、`completed`、`incomplete`。

可选

anyOf-1
object {3}

knowledge\_search\_call

显示子属性
隐藏子属性

type
string

固定值为：`knowledge_search_call`。

必选

id
string

本次请求的唯一标识。

可选

status
string

项目状态，支持：`in_progress`、`completed`、`incomplete`。

可选

first\_id
string

列表中的第一条数据的 ID。

可选

last\_id
string

列表中的最后一条数据的 ID。

可选

has\_more
boolean

标识是否还有更多数据未返回。

- `true`：存在未返回的数据。
- `false`：已返回全部数据。

可选

正确响应示例

错误响应示例

JSON

复制

```
{
    "object": "list",
    "data": [
        {
            "id": "msg-abc123",
            "type": "message",
            "role": "assistant",
            "content": [
                {
                    "type": "output_text",
                    "text": "今天的天气真不错！"
                }
            ],
            "status": "completed"
        }
    ],
    "first_id": "msg-***456",
    "last_id": "msg-***123",
    "has_more": false
}
```

JSON

复制

```
{
    "error": {
        "code": "invalid_value",
        "message": "parameter check failed, before id message-abc456 not found",
        "param": "before",
        "type": "invalid_request_error"
    },
    "id": "as-***ip9k3"
}
```

## 错误码

如果调用失败并返回报错信息，请参见错误码进行解决。

公共错误码：[查看公共错误码](https://cloud.baidu.com/doc/qianfan-api/s/Om9b4yj3w)

本接口专有错误码如下：

| HTTP状态码 | 类型 | 错误码 | 错误信息 | 说明 |
| --- | --- | --- | --- | --- |
| 500 | conflict\_error | resource\_already\_in\_use | previous response id resp-xxx is already in use | previous\_response\_id正在被其他请求占用 |

评价此篇文章

有帮助没帮助
