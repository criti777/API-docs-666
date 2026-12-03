# 创建模型响应

更新时间：2026-11-11

POST

https://qianfan.baidubce.com/v2/responses

本文介绍 Responses API 创建模型请求时的输入参数，供您使用接口时查阅字段含义。

## 支持模型列表

支持文本生成类模型，详细模型列表请参见[Responses API 使用指南-支持模型](https://cloud.baidu.com/doc/qianfan-docs/s/4mi400l1m)。

## 权限说明

调用本文API，需使用API Key鉴权方式。使用API Key鉴权调用API流程，具体调用流程，请查看[认证鉴权](https://cloud.baidu.com/doc/qianfan-api/s/ym9chdsy5)。

## 请求参数

Headers 参数

除公共头域外，无其它特殊头域

Body 参数

input
oneOf {2}

多选一且必需“只能”符合其中一个

发送给模型的文本、图像或文件输入，用于生成响应。

必选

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
oneOf {2}

多选一且必需“只能”符合其中一个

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

oneOf-1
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

oneOf-1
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

oneOf-1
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

oneOf-1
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

oneOf-1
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

oneOf-1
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

model
string

您需要调用的模型的ID（Model ID）。

必选

instructions
oneOf {2}

多选一且必需“只能”符合其中一个

可选

显示子属性
隐藏子属性

instructions
string

作为模型上下文中第一项插入的系统消息。

instructions
null

stream
oneOf {2}

多选一且必需“只能”符合其中一个

可选

显示子属性
隐藏子属性

stream
boolean

是否以流式接口的形式返回数据，默认false。

stream
null

frequency\_penalty
float

频率惩罚。设为正值时，惩罚已频繁出现的词元，降低重复率。
默认值因模型而异，取值范围：[-2.0, 2.0]。

可选

presence\_penalty
float

存在惩罚。设为正值时，惩罚所有已出现的词元，鼓励谈论新主题。
默认值因模型而异，取值范围：[-2.0, 2.0]。

可选

top\_p
oneOf {2}

多选一且必需“只能”符合其中一个

可选

显示子属性
隐藏子属性

top\_p
number

输出文本的多样性，取值越大，生成文本的多样性越强。默认为1。

top\_p
null

tools
anyOf {2}

可选择符合一个或多个

模型在生成响应时可调用的工具数组，支持按需选择下列多种类型对象。

可选

显示子属性
隐藏子属性

tools
object {2}

知识库工具。

显示子属性
隐藏子属性

type
string

工具类型，值为：`knowledge_search`。

必选

knowledgebase\_ids
string

知识库的ID。

必选

tools
object {4}

函数调用(Function Calls)工具。

显示子属性
隐藏子属性

parameters
map<JSON Schema>

描述函数参数的 JSON Schema 对象。

必选

name
string

要调用的函数名称。

必选

type
string

函数工具调用类型，固定值为`function`。

必选

description
string

函数的描述，模型使用此描述来决定是否调用该函数。

可选

store
boolean

是否存储生成的模型响应以供后续通过API检索，默认为 true。

可选

expire\_at
integer

设置存储的过期时刻。需传入 UTC Unix 时间戳（单位：秒），对 store（上下文存储）生效，默认保留3天。
取值范围：(创建时刻, 创建时刻+259200]，即最多保留3天。

可选

thinking
object {1}

控制模型是否开启深度思考模式。默认开启深度思考模式。

可选

显示子属性
隐藏子属性

type
string

- enabled：开启思考模式，模型先思考后回答。
- disabled：关闭思考模式，模型直接回答问题，不进行思考。

必选

previous\_response\_id
string

模型上一个响应的唯一 id，用于创建多轮对话。

可选

请求结构

复制

```
POST /v2/responses HTTP/1.1
Host: qianfan.baidubce.com
Authorization: Bearer <您的API Key>
Content-Type: application/json

{
    "input":"请介绍下百度千帆",
    "model":"qwen3-14b"
}
```

## 示例代码

请求示例

工具调用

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
            "content": "什么是百度千帆？"
        }
    ]
}'
```

复制

```
curl -X POST "https://qianfan.baidubce.com/v2/responses" \
-H "Host: qianfan.baidubce.com" \
-H "Authorization: Bearer <您的API Key>" \
-H "Content-Type: application/json" \
-d '{
    "tools": [
        {
            "type": "knowledge_search",
            "knowledgebase_ids": "8fb9950d-********-be65-449bc60f0544"
        },
        {
            "type": "function",
            "name": "get_current_weather",
            "description": "天气查询工具",
            "parameters": {
                    "properties": {
                        "location": {
                            "description": "地理位置，精确到市级别",
                            "type": "string"
                        },
                        "time": {
                            "description": "时间，格式为YYYY-MM-DD",
                            "type": "string"
                        }
                    }
                }
        }
    ],
    "input": [
        {
            "role": "user",
            "content": "我需要两项信息：第一，请从知识库中获取陶波湖的介绍？；第二，请调用天气查询功能来获取北京市今天的天气情况。"
        }
    ],
    "model": "qwen3-14b"
}'
```

## 返回响应

Headers 参数

除公共头域外，无其它特殊头域

返回参数

非流式响应参数

请参见：[The response object](https://cloud.baidu.com/doc/qianfan-api/s/Bmhsskbv5)

可选

流式响应参数

请参见：[流式响应](https://cloud.baidu.com/doc/qianfan-api/s/9mhsu5bhi)

可选

JSON

复制

```
{
    "id": "resp-abc123",
    "object": "response",
    "created_at": 1765357234,
    "status": "completed",
    "model": "qwen3-coder-30b-a3b-instruct",
    "output": [
        {
            "id": "msg-***b2cc7",
            "type": "message",
            "status": "completed",
            "role": "assistant",
            "content": [
                {
                    "type": "output_text",
                    "text": "百度千帆是百度推出的一站式大模型开发及应用构建平台。以下是其主要特点：\n\n## 核心功能\n- **模型开发**：提供大模型训练、调优工具\n- **应用构建**：支持快速构建AI应用\n- **模型部署**：简化模型上线和管理流程\n\n## 主要优势\n- **易用性**：提供可视化界面，降低技术门槛\n- **高效性**：加速从模型训练到应用部署的全过程\n- **集成性**：与百度其他AI产品和服务深度整合\n\n## 应用场景\n- 企业级AI应用开发\n- 智能客服系统\n- 内容创作辅助\n- 数据分析处理\n- 自然语言处理任务\n\n## 目标用户\n- AI开发者和工程师\n- 企业技术团队\n- 需要AI能力的各类组织\n\n千帆平台旨在帮助企业和个人更便捷地利用大模型技术，推动AI技术的普及和应用。"
                }
            ]
        }
    ],
    "usage": {
        "input_tokens": 13,
        "output_tokens": 212,
        "output_tokens_details": {
            "reasoning_tokens": 0
        },
        "total_tokens": 225
    },
    "store": true,
    "expire_at": 1765616434
}
```

评价此篇文章

有帮助没帮助
