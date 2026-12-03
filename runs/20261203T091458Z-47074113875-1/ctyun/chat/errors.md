# 文档概述

- 本文档适用于平台所有模型 API 接口，包括OpenAI 兼容接口、Anthropic 兼容 Messages 接口。
- 错误分为三层：**HTTP 状态码 + 协议层错误类型 + 平台自定义业务错误码**。
- 流式接口重要特性：HTTP 返回 200 不代表业务调用成功；推理过程异常会在 SSE 流内部返回错误事件。
- 不同兼容协议对外返回的 JSON 结构不一样，但底层平台业务错误码语义统一。

# 错误响应通用约定

## 非流式错误响应格式

### **OpenAI 兼容格式示例**

```
{
    "error": {
        "type:": "Invalid_request",
        "code": "missing_parameter",
        "message": "Missing required parameters"
    }
}
```

### **Anthropic 兼容格式示例**

```
{
    "type:": "Invalid_request",
    "error": {
        "code": "missing_parameter",
        "message": "Missing required parameters"
    }
}
```

## 流式 SSE 错误响应格式

### **OpenAI 兼容格式示例**

```
data: {"error": {...}}\n\n
```

### **Anthropic 兼容格式示例**

```
data: {"type":"error","error":{...}}\n\n
```

备注：HTTP Status=200，SSE 流中返回错误事件，不会走到正常结束事件，随后返回data: [DONE]关闭流。

# 公共返回字段说明

| **字段** | **说明** |
| --- | --- |
| type | 错误类型 |
| code | 错误码 |
| message | 人类可读错误描述，文案会迭代变更，不要用于代码判断 |

# http状态码总览表

| **HTTP 状态码** | **含义** | **说明** |
| --- | --- | --- |
| 400 | Bad Request | 请求体格式错误、参数校验失败、参数非法、安全围栏拦截 |
| 401 | Unauthorized | APIKEY认证失败 |
| 403 | Forbidden | 权限不足，无空间 / 模型调用权限 |
| 404 | Not Found | 接口地址不存在、模型不存在 |
| 422 | Unprocessable Entity | 参数语义校验失败，模型不支持该能力 |
| 429 | Too Many Requests | 限流、RPM/TPM 超限、配额耗尽 |
| 500 | Internal Server Error | 平台内部未知错误 |
| 503 | Service Unavailable | 模型服务过载、实例不可用 |
| 504 | Gateway Timeout | 超时 |

# 业务错误码对照表

## 请求参数类错误（400状态码）

| **错误type** | **错误code** | **错误message** |
| --- | --- | --- |
| Invalid\_request | json\_parse\_error | 请求体JSON解析失败 |
| Invalid\_request | missing\_parameter | 请求缺少必要的参数 |
| Invalid\_request | invalid\_parameter\_value | 请求参数取值有问题 |
| Invalid\_request | invalid\_endpoint | 请求url错误 |
| Invalid\_request | unsupported\_api\_provider | 当前模型不支持所请求的协议 |
| Invalid\_request | invalid\_http\_method | 请求method错误 |
| content\_policy\_violation | input\_content\_violation | 输入内容触发安全策略 |
| content\_policy\_violation | output\_content\_violation | 输出内容触发安全策略 |
| Invalid\_request | missing\_parameter\_model | 请求缺少必填参数：模型名称 |

## 认证失败（401状态码）

| **错误type** | **错误code** | **错误message** |
| --- | --- | --- |
| authentication\_error | api\_key\_not\_found | ApiKey不正确，请使用正确的ApiKey |
| authentication\_error | invalid\_api\_key | ApiKey被禁用或者被限额 |
| authentication\_error | no\_authentication\_credential | 未携带Authorization请求头 |
| authentication\_error | api\_key\_expired | ApiKey过期 |
| authentication\_error | apikey\_manual\_disabled | APIKEY被人工禁用 |
| authentication\_error | apikey\_unavailable | appkey已被禁用 |

## 无权限（403状态码）

| **错误type** | **错误code** | **错误message** |
| --- | --- | --- |
| account\_permission | product\_not\_activated | 产品未开通 |
| account\_permission | subaccount\_manual\_disabled | 子账号被手动禁用 |
| account\_permission | subaccount\_unavailable | 账号已被禁用，请联系管理员 |
| account\_permission | user\_manual\_disabled | 账号被手动禁用 |
| account\_permission | user\_unavailable | 用户已被禁用，请联系管理员 |
| account\_permission | account\_frozen | 用户被冻结 |
| account\_permission | account\_quota | 账号下的模型被禁用 |
| account\_permission | account\_abnormal | 账号异常 |
| order\_permission | order\_not\_found | 订单不存在 |
| model\_permission | model\_not\_activated | 模型未开通，请联系管理员 |
| model\_permission | model\_unavailable\_in\_region | 该区域暂时不支持该模型 |
| model\_permission | model\_no\_authorization | 模型未授权，请联系管理员 |
| account\_permission | ip\_not\_in\_whitelist | IP未加入白名单，禁止访问 |

## 找不到模型/请求内容（404状态码）

| **错误type** | **错误code** | **错误message** |
| --- | --- | --- |
| task\_not\_found | task\_not\_found | 任务不存在，请确认任务ID是否正确 |
| model\_offline | model\_offline | 模型已下线，请联系管理员 |
| model\_not\_found | model\_not\_found | 模型不存在 |

## 限流/限额（429状态码）

| **错误type** | **错误code** | **错误message** |
| --- | --- | --- |
| quota\_error | master\_account\_quota\_exhausted | 主账号已触发限额 |
| quota\_error | subaccount\_token\_quota | 子账号已触发限额 |
| quota\_error | apikey\_quota\_exhausted | ApiKey已触发限额 |
| quota\_error | user\_trial\_quota\_exhausted | 账号试用额度已用完 |
| quota\_error | subaccount\_trial\_quota\_exhausted | 子账号试用额度已用完 |
| quota\_error | apikey\_trial\_quota\_exhausted | APIKEY试用额度已用完 |
| quota\_error | package\_quota\_exceeded | 量包额度已用完 |
| quota\_error | model\_trial\_quota\_exhausted | 模型免费额度已用完 |
| rate\_limit\_error | apikey\_tpm\_limit | ApiKey请求 TPM 超限，请减少 tokens 后重试 |
| rate\_limit\_error | apikey\_rpm\_limit | ApiKey请求 RPM 超限，请稍后重试 |
| rate\_limit\_error | apikey\_ipm\_limit | ApiKey请求 IPM 超限，请稍后重试 |
| rate\_limit\_error | apikey\_qps\_limit | ApiKey触发 QPS 限流 |
| rate\_limit\_error | apikey\_conc\_limit | ApiKey并发已达上限，请稍后重试 |
| rate\_limit\_error | model\_tpm\_limit | 模型请求 TPM 超限，请减少 tokens 后重试 |
| rate\_limit\_error | model\_rpm\_limit | 模型请求 RPM 超限，请稍后重试 |
| rate\_limit\_error | model\_ipm\_limit | 模型请求 IPM 超限，请稍后重试 |
| rate\_limit\_error | model\_qps\_limit | 模型触发 QPS 限流 |
| rate\_limit\_error | model\_concurrency\_limit | 模型并发已达上限，请稍后重试 |
| rate\_limit\_error | subaccount\_concurrency\_limit | 子账号并发已达上限，请稍后重试 |
| rate\_limit\_error | subaccount\_tpm\_limit | 子账号请求 TPM 超限，请减少 tokens 后重试 |
| rate\_limit\_error | subaccount\_rpm\_limit | 子账号请求 RPM 超限，请稍后重试 |
| rate\_limit\_error | subaccount\_ipm\_limit | 子账号请求 IPM 超限，请稍后重试 |
| rate\_limit\_error | subaccount\_qps\_limit | 子账号触发 QPS 限流 |

## 内部软件异常（500状态码）

| **错误type** | **错误code** | **错误message** |
| --- | --- | --- |
| server\_error | database\_error | 内部数据查找失败 |
| server\_error | data\_parse\_error | 内部数据解析异常 |
| server\_error | no\_available\_provider\_group | 无可用的模型服务商 |
| server\_error | no\_available\_provider | 无可用的模型服务商 |
| server\_error | server\_error | 服务处理请求时发生未知内部错误 |

## 过载/超时（503/504状态码）

| **错误type** | **错误code** | **错误message** |
| --- | --- | --- |
| server\_error | model\_overloaded | 模型负载过高 |
| server\_error | model\_call\_failed | 模型调用失败 |
| server\_error | model\_request\_timeout | 模型请求超时 |
