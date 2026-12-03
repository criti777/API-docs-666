# anthropic-claude-api-compatibility

Updated at：2026-11-30

# Anthropic Claude API Compatibility

Qianfan provides an Anthropic Claude API-compatible interface. You can use your existing Anthropic SDK and seamlessly switch to Qianfan's model service by simply updating the API Key and base URL.

This compatibility also allows you to connect Claude Code directly to the Qianfan platform.

## Supported Scope

All **Chat** API endpoints on the Qianfan platform are compatible with the **Anthropic Claude API** specification.

## Anthropic API Calls

### HTTP Request Example

Bash

Copy

```
1curl --location 'https://api.baiduqianfan.ai/anthropic/v1/messages' \
2--header 'x-api-key: your-api-key' \
3--header 'anthropic-version: 2023-06-01' \
4--header 'Content-Type: application/json' \
5--data '{
6    "model": "deepseek-v3.2",
7    "max_tokens": 1000,
8    "messages": [
9        {
10            "role": "user",
11            "content": [
12                {
13                    "type": "text",
14                    "text": "Hello"
15                }
16            ]
17        }
18    ],
19    "stream": true
20}'
```

### Anthropic SDK Compatibility

Python

Copy

```
1import anthropic
2
3client = anthropic.Anthropic(
4    base_url="https://api.baiduqianfan.ai/anthropic",
5    api_key="your-api-key",
6    default_headers={"appid": ""}, # Enter a custom appid here, or leave it empty to use the default appid.
7)
8
9message = client.messages.create(
10    model="deepseek-v3.2",  # Use a model from the Qianfan platform.
11    max_tokens=1024,
12    messages=[{"role": "user", "content": "Hello!"}]
13)
14print(message.content)
```

## Claude Code Usage Example

1. Install Claude Code.

   Bash

   Copy

   ```
   1npm install -g @anthropic-ai/claude-code
   ```
2. Create the configuration file: `vim ~/.claude.json`.

   JSON

   Copy

   ```
   1{
   2  "hasCompletedOnboarding": true
   3}
   ```

   **Note:** On first use, Claude Code may require you to log in to your Anthropic account. Adding this configuration skips that step.
3. Create the configuration file: `vim ~/.claude/settings.json`.

   JSON

   Copy

   ```
   1{
   2    "env": {
   3        "ANTHROPIC_AUTH_TOKEN": "your-qianfan-api-key",
   4        "ANTHROPIC_BASE_URL": "https://api.baiduqianfan.ai/anthropic",
   5        "CLAUDE_CODE_MAX_OUTPUT_TOKENS": "16000",
   6        "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": 1,
   7        "API_TIMEOUT_MS": 600000,
   8        "ANTHROPIC_MODEL": "kimi-k2.5",
   9        "ANTHROPIC_SMALL_FAST_MODEL": "kimi-k2.5",
   10        "ANTHROPIC_DEFAULT_HAIKU_MODEL": "kimi-k2.5",
   11        "ANTHROPIC_DEFAULT_SONNET_MODEL": "kimi-k2.5",
   12        "ANTHROPIC_DEFAULT_OPUS_MODEL": "kimi-k2.5"
   13    },
   14    "permissions": {
   15        "allow": [
   16
   17        ],
   18        "deny": [
   19
   20        ]
   21    }
   22}
   ```

   **Configuration Notes**

   - For the full list of environment variables, see [Claude Code Environment Variables](https://code.claude.com/docs/en/settings#environment-variables).
   - If using a custom appid, set the corresponding value for `appid` in `ANTHROPIC_CUSTOM_HEADERS`. Full example: `"ANTHROPIC_CUSTOM_HEADERS": "appid:your-appid"`
   - `API_TIMEOUT_MS`: Increase the request timeout duration.
   - `CLAUDE_CODE_MAX_OUTPUT_TOKENS`: Configure based on the model's maximum output tokens. See [Model Documentation](https://intl.cloud.baidu.com/en/doc/qianfan/s/7m95lyy43-intl-en).
   - `MAX_THINKING_TOKENS`: Configure based on the model's maximum reasoning chain length. See [Model Documentation](https://intl.cloud.baidu.com/en/doc/qianfan/s/7m95lyy43-intl-en).
   - `ANTHROPIC_BASE_URL`: `https://api.baiduqianfan.ai/anthropic`
   - `ANTHROPIC_MODEL`: Recommended: `deepseek-v3.2`
   - `ANTHROPIC_SMALL_FAST_MODEL`: Recommended: `deepseek-v3.2`
4. Start Claude Code.

   Bash

   Copy

   ```
   1cd your-project
   2claude
   ```

## Claude Agent SDK Compatibility

Python

Copy

```
1import asyncio
2from claude_agent_sdk import query, ClaudeAgentOptions
3import os
4
5os.environ['ANTHROPIC_BASE_URL'] = 'https://api.baiduqianfan.ai/anthropic'
6os.environ['ANTHROPIC_API_KEY'] = 'your-api-key'
7
8async def main():
9    options = ClaudeAgentOptions(
10        system_prompt="You are an expert Python developer",
11        model="deepseek-v3.2",
12        permission_mode='acceptEdits'
13    )
14
15    async for message in query(
16        prompt="Create a Python quick sort function",
17        options=options
18    ):
19        print(message)
20
21asyncio.run(main())
```
