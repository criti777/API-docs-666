API REFERENCE

# Create a Message

Creates a model response for the given chat conversation.

loading...

POST

/`messages`

Copy

## [Authorization](https://api-docs.siliconflow.cn/docs/api/messages-post#authorization)

AuthorizationBearer <token>required

Set the header 'Authorization: Bearer {your API key}' for authentication

In: `header`

## [Header Parameters](https://api-docs.siliconflow.cn/docs/api/messages-post#header-parameters)

X-Trace-Idstring

Request trace ID. You can pass a custom value to mark the request; if omitted, the platform generates one automatically. For troubleshooting, either this value or the x-siliconcloud-trace-id in the response header can be provided.

traceparentstring

The W3C Trace Context standard tracing header. When present, the platform uses its trace-id part as the tracing identifier of the request.

## [Request Body](https://api-docs.siliconflow.cn/docs/api/messages-post#request-body)

LLMVLM

modelstringrequired

Corresponding Model Name. To better enhance service quality, we will make periodic changes to the models provided by this service, including but not limited to model on/offlining and adjustments to model service capabilities. We will notify you of such changes through appropriate means such as announcements or message pushes where feasible.**For a complete list of available models, please check the [Models](https://cloud.siliconflow.cn/models?types=chat)**.

Example`"deepseek-ai/DeepSeek-V4-Flash"`

messagesarray<object>required

A list of messages comprising the conversation.

Array Item

systemstring | array<Text>

System prompt.
A system prompt is a way of providing context and instructions to llm, such as specifying a particular goal or role.

Array Item

stop\_sequencesStop Sequences

Custom text sequences that will cause the model to stop generating.
Our models will normally stop when they have naturally completed their turn, which will result in a response `stop_reason` of `"end_turn"`.
If you want the model to stop generating when it encounters custom strings of text, you can use the `stop_sequences` parameter. If the model encounters one of the custom sequences, the response `stop_reason` value will be `"stop_sequence"` and the response `stop_sequence` value will contain the matched stop sequence.

streamboolean

If set, tokens are returned as Server-Sent Events as they are made available. Stream terminates with `data: [DONE]`

Value in`false | true`

Example`true`

max\_tokensintegerrequired

The maximum number of tokens to generate, excluding chain-of-thought. Avoid setting max\_tokens to the window's upper bound; reserve ~10k tokens as buffer for input and system overhead.

temperaturenumber

Determines the degree of randomness in the response.

Format`float`

Range`value <= 2`

Example`0.7`

top\_pnumber

An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top\_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.
We generally recommend altering this or temperature but not both.

Format`float`

Range`value <= 1`

Example`0.7`

top\_knumber

Format`float`

Range`value <= 100`

Example`50`

toolsarray<object>

Each tool definition includes:

- `name`: Name of the tool.
- `description`: Optional, but strongly-recommended
  description of the tool.
- `input_schema`: [JSON
  schema](https://json-schema.org/draft/2020-12) for the
  tool `input` shape that the model will produce in
  `tool_use` output content blocks.

Array Item

tool\_choiceAuto | Tool | None

How the model should use the provided tools. The model can use a specific tool, any available tool, decide by itself, or not use tools at all.

AutoToolNone

The model will automatically decide whether to use tools.

disable\_parallel\_tool\_useDisable Parallel Tool Use

Whether to disable parallel tool use.
Defaults to `false`. If set to `true`, the model will output at most one tool use.

typeTyperequired

Value in`"auto"`

The model will use the specified tool with `tool_choice.name`.

disable\_parallel\_tool\_useDisable Parallel Tool Use

Whether to disable parallel tool use.
Defaults to `false`. If set to `true`, the model will output exactly one tool use.

nameNamerequired

The name of the tool to use.

typeTyperequired

Value in`"tool"`

The model will not be allowed to use tools.

typeTyperequired

Value in`"none"`

thinkingThinkingDisabled | ThinkingEnabled

Thinking control parameter. Used to enable or disable the model's thinking (chain-of-thought) functionality.

ThinkingDisabledThinkingEnabled

Disables thinking.

typestringrequired

Disables thinking.

Value in`"disabled"`

Enables thinking and controls the thinking length via budget\_tokens.

typestringrequired

Enables thinking.

Value in`"enabled"`

budget\_tokensintegerrequired

The token budget for thinking, controlling the length of the thinking chain.

Example`1024`

modelstringrequired

Corresponding Model Name. To better enhance service quality, we will make periodic changes to the models provided by this service, including but not limited to model on/offlining and adjustments to model service capabilities. We will notify you of such changes through appropriate means such as announcements or message pushes where feasible.**For a complete list of available [vision input models](https://cloud.siliconflow.cn/me/models?tags=VLM), please check [Models]**.

Example`"moonshotai/Kimi-K2.7-Code"`

messagesarray<object>required

A list of messages comprising the conversation.

Array Item

systemstring | array<Text>

System prompt.
A system prompt is a way of providing context and instructions to llm, such as specifying a particular goal or role.

Array Item

stop\_sequencesStop Sequences

Custom text sequences that will cause the model to stop generating.
Our models will normally stop when they have naturally completed their turn, which will result in a response `stop_reason` of `\"end_turn\"`.
If you want the model to stop generating when it encounters custom strings of text, you can use the `stop_sequences` parameter. If the model encounters one of the custom sequences, the response `stop_reason` value will be `\"stop_sequence\"` and the response `stop_sequence` value will contain the matched stop sequence.

streamboolean

If set, tokens are returned as Server-Sent Events as they are made available. Stream terminates with `data: [DONE]`

Value in`false | true`

Example`true`

max\_tokensintegerrequired

The maximum number of tokens to generate, excluding chain-of-thought. Avoid setting max\_tokens to the window's upper bound; reserve ~10k tokens as buffer for input and system overhead.

temperaturenumber

Determines the degree of randomness in the response.

Format`float`

Range`value <= 2`

Example`0.7`

top\_pnumber

An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top\_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.
We generally recommend altering this or temperature but not both.

Format`float`

Range`0.1 <= value <= 1`

Example`0.7`

top\_knumber

Format`float`

Range`value <= 100`

Example`50`

toolsarray<object>

Each tool definition includes:

- `name`: Name of the tool.
- `description`: Optional, but strongly-recommended
  description of the tool.
- `input_schema`: [JSON
  schema](https://json-schema.org/draft/2020-12) for the
  tool `input` shape that the model will produce in
  `tool_use` output content blocks.

Array Item

tool\_choiceAuto | Tool | None

How the model should use the provided tools. The model can use a specific tool, any available tool, decide by itself, or not use tools at all.

AutoToolNone

The model will automatically decide whether to use tools.

disable\_parallel\_tool\_useDisable Parallel Tool Use

Whether to disable parallel tool use.
Defaults to `false`. If set to `true`, the model will output at most one tool use.

typeTyperequired

Value in`"auto"`

The model will use the specified tool with `tool_choice.name`.

disable\_parallel\_tool\_useDisable Parallel Tool Use

Whether to disable parallel tool use.
Defaults to `false`. If set to `true`, the model will output exactly one tool use.

nameNamerequired

The name of the tool to use.

typeTyperequired

Value in`"tool"`

The model will not be allowed to use tools.

typeTyperequired

Value in`"none"`

thinkingThinkingDisabled | ThinkingEnabled

Thinking control parameter. Used to enable or disable the model's thinking (chain-of-thought) functionality.

ThinkingDisabledThinkingEnabled

Disables thinking.

typestringrequired

Disables thinking.

Value in`"disabled"`

Enables thinking and controls the thinking length via budget\_tokens.

typestringrequired

Enables thinking.

Value in`"enabled"`

budget\_tokensintegerrequired

The token budget for thinking, controlling the length of the thinking chain.

Example`1024`

## [Response Headers](https://api-docs.siliconflow.cn/docs/api/messages-post#response-headers)

x-siliconcloud-trace-idstring

Request trace ID. The unique identifier for this request, useful for log lookup and troubleshooting. Generated by the platform when X-Trace-Id is not provided, and echoed back as-is when it is. When troubleshooting, either trace ID can be provided.

## [Response Body](https://api-docs.siliconflow.cn/docs/api/messages-post#response-body)

### 200

The response from the model.

TypeScript Definitions

Use the response body type in TypeScript.

Copy

idstring

typeType

Object type.

For Messages, this is always `"message"`.

Default`"message"`

Value in`"message"`

roleRole

Conversational role of the generated message.

This will always be `"assistant"`.

Default`"assistant"`

Value in`"assistant"`

contentContent

Content generated by the model.
This is an array of content blocks, each of which has a `type` that determines its shape.
Example:

```
[{"type": "text", "text": "Hi"}]
```

If the request input `messages` ended with an `assistant` turn, then the response `content` will continue directly from that last turn. You can use this to constrain the model's output.
For example, if the input `messages` were:

```
[
  {"role": "user", "content": "What's the Greek name for Sun? (A) Sol (B) Helios (C) Sun"},
  {"role": "assistant", "content": "The best answer is ("}
]
```

Then the response `content` might be:

```
[{"type": "text", "text": "B)"}]
```

Array Item

modelModel

The model that handled the request.

stop\_reasonStop Reason

The reason that we stopped.
This may be one the following values:

- `"end_turn"`: the model reached a natural stopping point or one of your provided custom `stop_sequences` was generated
- `"max_tokens"`: we exceeded the requested `max_tokens` or the model's maximum
- `"tool_use"`: the model invoked one or more tools
- `"refusal"`: when streaming classifiers intervene to handle potential policy violations
  In non-streaming mode this value is always non-null. In streaming mode, it is null in the `message_start` event and non-null otherwise.

stop\_sequenceStop Sequence

Which custom stop sequence was generated, if any.
This value will be a non-null string if one of your custom stop sequences was generated.

usageUsage

Show Attributes

### 400

### 401

### 403

### 404

### 429

### 503

### 504

cURLpythoncURL-Visionpython-Advanced

```
curl --request POST \
  --url https://api.siliconflow.cn/v1/messages \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "deepseek-ai/DeepSeek-V4-Flash",
    "messages": [
      {"role": "user", "content": "Hello, please introduce yourself."}
    ],
    "max_tokens": 4096
  }'
```

```
import requests

url = "https://api.siliconflow.cn/v1/messages"
payload = {
    "model": "deepseek-ai/DeepSeek-V4-Flash",
    "messages": [
        {"role": "user", "content": "Hello, please introduce yourself."}
    ],
    "max_tokens": 4096
}
headers = {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)
print(response.text)
```

```
curl --request POST \
  --url https://api.siliconflow.cn/v1/messages \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ***" \
  -d '{
    "model": "moonshotai/Kimi-K2.7-Code",
    "messages": [
      {
        "role": "user",
        "content": [
          {"type": "text", "text": "Describe this image"},
          {"type": "image", "source": {"type": "url", "url": "https://example.com/image.jpg"}}
        ]
      }
    ],
    "max_tokens": 4096
  }'
```

```
import requests

url = "https://api.siliconflow.cn/v1/messages"
payload = {
    "model": "deepseek-ai/DeepSeek-V4-Flash",
    "messages": [
        {"role": "user", "content": "What is the weather like in Boston today?"},
        {"role": "assistant", "content": "Boston is sunny today, 20°C."},
        {"role": "user", "content": "What about New York?"}
    ],
    "max_tokens": 4096,
    "stream": True,
    "tools": [
        {
            "name": "get_current_weather",
            "description": "Get the current weather in a given location",
            "input_schema": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city and state, e.g. San Francisco, CA"
                    },
                    "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]}
                },
                "required": ["location"]
            }
        }
    ],
    "tool_choice": {"type": "auto"}
}
headers = {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers, stream=True)
for line in response.iter_lines():
    if line:
        print(line.decode("utf-8"))
```

200400401403404429503504

### Default

```
{
  "content": [
    {
      "type": "thinking",
      "thinking": "...",
      "signature": "tvshsltrjs"
    },
    {
      "text": "Hello! I'm GLM, trained by Z.ai. How can I assist you today? Whether you have questions or just want to chat, I'm happy to help.",
      "type": "text"
    }
  ],
  "id": "msg_T15jjp718fACotrwiLp3KwVu",
  "model": "deepseek-ai/DeepSeek-V4-Flash",
  "role": "assistant",
  "stop_reason": "end_turn",
  "stop_sequence": null,
  "type": "message",
  "usage": {
    "input_tokens": 6,
    "output_tokens": 215
  }
}
```

### Streaming

### Function

```
{
  "code": 20012,
  "message": "string",
  "data": "string"
}
```

```
"Invalid token"
```

```
"Forbidden"
```

```
"404 page not found"
```

```
{
  "message": "Request was rejected due to rate limiting. If you want more, please contact [redacted-email]. Details:TPM limit reached.",
  "data": "string"
}
```

```
{
  "code": 50505,
  "message": "Model service overloaded. Please try again later.",
  "data": "string"
}
```

```
"string"
```

[Create a Chat Completion POST

Creates a model response for the given chat conversation.](https://api-docs.siliconflow.cn/docs/api/chat-completions-post)[Create a System One decision request (TypeSafe) POST

[Alpha]Make yes/no judgments, option selections, or scoring assessments based on the given input, suited for quick decision scenarios.
This API is still in a testing and validation stage; it may be adjusted or discontinued.
Currently free of charge; if charging starts, it will be announced separately.](https://api-docs.siliconflow.cn/docs/api/systemone-post)
