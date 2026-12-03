API REFERENCE

# Create a Chat Completion

Creates a model response for the given chat conversation.

loading...

POST

/`chat`/`completions`

Copy

## [Authorization](https://api-docs.siliconflow.cn/docs/api/chat-completions-post#authorization)

AuthorizationBearer <token>required

Set the header 'Authorization: Bearer {your API key}' for authentication

In: `header`

## [Header Parameters](https://api-docs.siliconflow.cn/docs/api/chat-completions-post#header-parameters)

X-Trace-Idstring

Request trace ID. You can pass a custom value to mark the request; if omitted, the platform generates one automatically. For troubleshooting, either this value or the x-siliconcloud-trace-id in the response header can be provided.

traceparentstring

The W3C Trace Context standard tracing header. When present, the platform uses its trace-id part as the tracing identifier of the request.

## [Request Body](https://api-docs.siliconflow.cn/docs/api/chat-completions-post#request-body)

LLMVLM

modelstringrequired

Corresponding Model Name. We periodically update our models to enhance service quality. Changes may include model on/offlining or capability adjustments. We will strive to notify you via announcements or push messages. **For a complete list of available models, please check the [Models](https://cloud.siliconflow.cn/models?types=chat)**.

Example`"deepseek-ai/DeepSeek-V4-Flash"`

messagesarray<object>required

A list of messages comprising the conversation.

Array Item

streamboolean

If set, tokens are returned as Server-Sent Events as they are made available. Stream terminates with `data: [DONE]`

Value in`false | true`

max\_tokensinteger

The maximum number of tokens to generate, excluding chain-of-thought. Avoid setting max\_tokens to the window's upper bound; reserve ~10k tokens as buffer for input and system overhead.

enable\_thinkingboolean

Switches between thinking and non-thinking modes. This field applies to most [reasoning models](https://cloud.siliconflow.cn/me/models?tags=Reasoning).

Value in`false | true`

thinking\_budgetinteger

Maximum number of tokens for chain-of-thought output. This field applies to most [reasoning models](https://cloud.siliconflow.cn/me/models?tags=Reasoning).

Range`128 <= value <= 32768`

reasoning\_effortstring

This field applies to Pro/deepseek-ai/DeepSeek-V4, deepseek-ai/DeepSeek-V4-Flash, and Pro/zai-org/GLM-5.2.
In thinking mode, the default effort for regular requests is high; for certain complex agent-type requests (such as Claude Code, OpenCode), the effort is automatically set to max.
In thinking mode, for compatibility reasons, low and medium are mapped to high, and xhigh is mapped to max.

Value in`"high" | "max"`

min\_pnumber

Dynamic filtering threshold that adapts based on token probabilities.This field only applies to Qwen3.

Format`float`

Range`value <= 1`

stopstring | array<string>

Up to 4 sequences where the API will stop generating further tokens. The returned text will not contain the stop sequence.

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

frequency\_penaltynumber

Number between -2.0 and 2.0. Positive values penalize new tokens based on
their existing frequency in the text so far, decreasing the model's
likelihood to repeat the same line verbatim.

Format`float`

Range`-2 <= value <= 2`

ninteger

Number of generations to return

Example`1`

response\_formatText | JSON schema | JSON object

An object specifying the format that the model must output.

Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
Structured Outputs which ensures the model will match your supplied JSON
schema.

Setting to `{ "type": "json_object" }` enables the older JSON mode, which
ensures the message the model generates is valid JSON. Using `json_schema`
is preferred for models that support it.

TextJSON schemaJSON object

Default response format. Used to generate text responses.

typestringrequired

The type of response format being defined. Always `text`.

Value in`"text"`

JSON Schema response format. Used to generate structured JSON responses.

typestringrequired

The type of response format being defined. Always `json_schema`.

Value in`"json_schema"`

json\_schemaJSON schemarequired

Structured Outputs configuration options, including a JSON Schema.

Recursive

JSON object response format. An older method of generating JSON responses.
Using `json_schema` is recommended for models that support it. Note that the
model will not generate JSON without a system or user message instructing it
to do so.

typestringrequired

The type of response format being defined. Always `json_object`.

Value in`"json_object"`

toolsarray<object>

A list of tools the model may call. Currently, only functions are supported as a tool. Use this to provide a list of functions the model may generate JSON inputs for. A max of 128 functions are supported.

Array Item

modelstringrequired

Corresponding Model Name. To better enhance service quality, we will make periodic changes to the models provided by this service, including but not limited to model on/offlining and adjustments to model service capabilities. We will notify you of such changes through appropriate means such as announcements or message pushes where feasible.**For a complete list of available [vision input models](https://cloud.siliconflow.cn/me/models?tags=VLM), please check [Models]**.

Example`"moonshotai/Kimi-K2.7-Code"`

messagesarray<object>required

A list of messages comprising the conversation.

Array Item

streamboolean

If set, tokens are returned as Server-Sent Events as they are made available. Stream terminates with `data: [DONE]`

max\_tokensinteger

The maximum number of tokens to generate, excluding chain-of-thought. Avoid setting max\_tokens to the window's upper bound; reserve ~10k tokens as buffer for input and system overhead.

stoparray<string> | string | string

Up to 4 sequences where the API will stop generating further tokens. The returned text will not contain the stop sequence.

Default`[]`

temperaturenumber

Determines the degree of randomness in the response.

Default`0.7`

Format`float`

Example`0.7`

top\_pnumber

An alternative to sampling with temperature, called nucleus sampling, where the model considers the results of the tokens with top\_p probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered.
We generally recommend altering this or temperature but not both.

Format`float`

Example`0.7`

top\_knumber

Default`50`

Format`float`

Example`50`

frequency\_penaltynumber

Number between -2.0 and 2.0. Positive values penalize new tokens based on
their existing frequency in the text so far, decreasing the model's
likelihood to repeat the same line verbatim.

Default`0.5`

Format`float`

Example`0.5`

ninteger

Number of generations to return

Default`1`

Example`1`

response\_formatText | JSON schema | JSON object

An object specifying the format that the model must output.

Setting to `{ "type": "json_schema", "json_schema": {...} }` enables
Structured Outputs which ensures the model will match your supplied JSON
schema.

Setting to `{ "type": "json_object" }` enables the older JSON mode, which
ensures the message the model generates is valid JSON. Using `json_schema`
is preferred for models that support it.

TextJSON schemaJSON object

Default response format. Used to generate text responses.

typestringrequired

The type of response format being defined. Always `text`.

Value in`"text"`

JSON Schema response format. Used to generate structured JSON responses.

typestringrequired

The type of response format being defined. Always `json_schema`.

Value in`"json_schema"`

json\_schemaJSON schemarequired

Structured Outputs configuration options, including a JSON Schema.

Recursive

JSON object response format. An older method of generating JSON responses.
Using `json_schema` is recommended for models that support it. Note that the
model will not generate JSON without a system or user message instructing it
to do so.

typestringrequired

The type of response format being defined. Always `json_object`.

Value in`"json_object"`

enable\_thinkingboolean

Switches between thinking and non-thinking modes. This field applies to most [reasoning models](https://cloud.siliconflow.cn/me/models?tags=Reasoning).

Value in`false | true`

thinking\_budgetinteger

Maximum number of tokens for chain-of-thought output. This field applies to most [reasoning models](https://cloud.siliconflow.cn/me/models?tags=Reasoning).

Range`128 <= value <= 32768`

reasoning\_effortstring

This field applies to Pro/deepseek-ai/DeepSeek-V4, deepseek-ai/DeepSeek-V4-Flash, and Pro/zai-org/GLM-5.2.
In thinking mode, the default effort for regular requests is high; for certain complex agent-type requests (such as Claude Code, OpenCode), the effort is automatically set to max.
In thinking mode, for compatibility reasons, low and medium are mapped to high, and xhigh is mapped to max.

Value in`"high" | "max"`

min\_pnumber

Dynamic filtering threshold that adapts based on token probabilities.This field only applies to Qwen3.

Format`float`

Range`value <= 1`

toolsarray<object>

A list of tools the model may call. Currently, only functions are supported as a tool. Use this to provide a list of functions the model may generate JSON inputs for. A max of 128 functions are supported.

Array Item

## [Response Headers](https://api-docs.siliconflow.cn/docs/api/chat-completions-post#response-headers)

x-siliconcloud-trace-idstring

Request trace ID. The unique identifier for this request, useful for log lookup and troubleshooting. Generated by the platform when X-Trace-Id is not provided, and echoed back as-is when it is. When troubleshooting, either trace ID can be provided.

## [Response Body](https://api-docs.siliconflow.cn/docs/api/chat-completions-post#response-body)

### 200

The response from the model.

TypeScript Definitions

Use the response body type in TypeScript.

Copy

idstring

choicesarray<object>

Array Item

usageobject

Show Attributes

createdinteger

modelstring

objectstring

Value in`"chat.completion"`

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
  --url https://api.siliconflow.cn/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "deepseek-ai/DeepSeek-V4-Flash",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello, please introduce yourself."}
    ]
  }'
```

```
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://api.siliconflow.cn/v1"
)

response = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4-Flash",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello, please introduce yourself."}
    ]
)
print(response.choices[0].message.content)
```

```
curl --request POST \
  --url https://api.siliconflow.cn/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ***" \
  -d '{
    "model": "moonshotai/Kimi-K2.7-Code",
    "messages": [
      {
        "role": "user",
        "content": [
          {"type": "text", "text": "Describe this image"},
          {"type": "image_url", "image_url": {"url": "https://example.com/image.jpg"}}
        ]
      }
    ],
    "max_tokens": 4096
  }'
```

```
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://api.siliconflow.cn/v1"
)

tools = [
  {
    "type": "function",
    "function": {
      "name": "get_current_weather",
      "description": "Get the current weather in a given location",
      "parameters": {
        "type": "object",
        "properties": {
          "location": {
            "type": "string",
            "description": "The city and state, e.g. San Francisco, CA",
          },
          "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]},
        },
        "required": ["location"],
      },
    }
  }
]

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the weather like in Boston today?"},
    {"role": "assistant", "content": "Boston is sunny today, 20°C."},
    {"role": "user", "content": "What about New York?"}
]

stream = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4-Flash",
    messages=messages,
    tools=tools,
    tool_choice="auto",
    stream=True,
)

for chunk in stream:
    delta = chunk.choices[0].delta
    if delta.content:
        print(delta.content, end="", flush=True)
    if delta.tool_calls:
```

200400401403404429503504

### Default

```
{
  "id": "019bdaa55225ef854b320e9b838f77ce",
  "object": "chat.completion",
  "created": 1768899826,
  "model": "deepseek-ai/DeepSeek-V4-Flash",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "你好！...",
        "reasoning_content": "..."
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 15,
    "completion_tokens": 1540,
    "total_tokens": 1555,
    "completion_tokens_details": {
      "reasoning_tokens": 1190
    },
    "prompt_tokens_details": {
      "cached_tokens": 0
    },
    "prompt_cache_hit_tokens": 0,
    "prompt_cache_miss_tokens": 15
  },
  "system_fingerprint": ""
}
```

### Streaming

### Image input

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

[Community Scenarios and Applications](https://api-docs.siliconflow.cn/docs/usercases/awesome-user-cases)[Create a Message POST

Creates a model response for the given chat conversation.](https://api-docs.siliconflow.cn/docs/api/messages-post)
