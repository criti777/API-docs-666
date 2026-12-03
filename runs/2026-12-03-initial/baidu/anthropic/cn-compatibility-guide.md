# Anthropic Claude API 兼容

更新时间：2026-03-13

千帆提供与 Anthropic Claude API 兼容的接口，您可以使用现有的 Anthropic SDK，只需要简单修改 API Key和 Base URL，就能无缝切换到千帆平台的模型服务。

通过Anthropic Claude API 兼容，你可以直接使用Claude Code对接千帆平台。

## 支持范围

千帆平台上 **全量 Chat 对话** 接口都兼容**Anthropic Claude API**规范。

## Anthropic API 调用

### Http请求示例

Bash

复制

```
1curl --location 'https://qianfan.baidubce.com/anthropic/v1/messages' \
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
14                    "text": "你好"
15                }
16            ]
17        }
18    ],
19    "stream": true
20}'
```

### anthropic SDK 兼容

Python

复制

```
1import anthropic
2
3client = anthropic.Anthropic(
4    base_url="https://qianfan.baidubce.com/anthropic",
5    api_key="your-api-key",
6    default_headers={"appid": ""}, # 如果使用自定义 appid，请在此处填写，否则留空，使用默认 appid
7)
8
9message = client.messages.create(
10    model="deepseek-v3.2",  # 使用千帆平台模型
11    max_tokens=1024,
12    messages=[{"role": "user", "content": "Hello!"}]
13)
14print(message.content)
```

## Claude Code使用示例

1. 安装

Bash

复制

```
1npm install -g @anthropic-ai/claude-code
```

2. 创建配置文件：`vim ~/.claude.json`

JSON

复制

```
1{
2  "hasCompletedOnboarding": true
3}
```

说明：初次使用 claude code 时，可能会强制要求登录 Anthropic 账户。添加此配置，可以跳过该流程。

3. 创建配置文件：`vim ~/.claude/settings.json`

JSON

复制

```
1{
2    "env": {
3        "ANTHROPIC_AUTH_TOKEN": "your-qianfan-api-key",
4        "ANTHROPIC_BASE_URL": "https://qianfan.baidubce.com/anthropic",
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

**配置说明**

- 全量参数，请参考官方文档：<https://code.claude.com/docs/en/settings#environment-variables>
- 如果使用自定义 appid，请求补全 ANTHROPIC\_CUSTOM\_HEADERS当中 appid 对应的 value 值，完整示例如下：`"ANTHROPIC_CUSTOM_HEADERS": "appid:your-appid"`
- API\_TIMEOUT\_MS：放大 timeout 超时时间
- CLAUDE\_CODE\_MAX\_OUTPUT\_TOKENS：参考千帆平台模型[文档](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Wm9cvy6rl)当中的最大输出进行配置。
- MAX\_THINKING\_TOKENS：参考千帆平台模型[文档](https://cloud.baidu.com/doc/WENXINWORKSHOP/s/Wm9cvy6rl)当中的最大思维链长度配置。
- ANTHROPIC\_BASE\_URL：`https://qianfan.baidubce.com/anthropic`
- ANTHROPIC\_MODEL：推荐`deepseek-v3.2`
- ANTHROPIC\_SMALL\_FAST\_MODEL：推荐`deepseek-v3.2`

4. 启动

Bash

复制

```
1cd your-project
2claude
```

## Claude Agent SDK兼容

Python

复制

```
1import asyncio
2from claude_agent_sdk import query, ClaudeAgentOptions
3import os
4
5os.environ['ANTHROPIC_BASE_URL'] = 'https://qianfan.baidubce.com/anthropic'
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

评价此篇文章

有帮助没帮助
