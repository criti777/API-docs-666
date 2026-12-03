# 查询模型响应

更新时间：2026-11-11

GET

https://qianfan.baidubce.com/v2/responses/{response\_id}

通过 response id 获取模型响应。

## 权限说明

调用本文API，需使用API Key鉴权方式。使用API Key鉴权调用API流程，具体调用流程，请查看[认证鉴权](https://cloud.baidu.com/doc/qianfan-api/s/ym9chdsy5)。

## 请求参数

Headers 参数

除公共头域外，无其它特殊头域

URL 参数

response\_id
string

待检索的响应 id。

可选

请求结构

复制

```
GET /v2/responses/resp-abc123 HTTP/1.1
Host: qianfan.baidubce.com
Authorization: Bearer <您的API Key>
Content-Type: application/json
```

## 示例代码

请求示例

复制

```
curl https://qianfan.baidubce.com/v2/responses/resp-abc123 \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer <您的API Key>"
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

正确响应示例

错误响应示例

JSON

复制

```
{
    "id": "resp-****75mmr",
    "object": "response",
    "created_at": 1763021238,
    "status": "completed",
    "model": "qwen3-14b",
    "output": [
        {
            "id": "msg-*****kk6js",
            "type": "message",
            "status": "completed",
            "role": "assistant",
            "content": [
                {
                    "type": "output_text",
                    "text": "百度千帆（Baidu Qianfan）是百度公司推出的一站式人工智能开发平台，旨在为开发者、企业和研究机构提供全面的人工智能工具和服务，帮助用户更高效地构建、训练和部署人工智能模型。\n\n### 百度千帆的核心特点：\n\n1. **模型即服务（MaaS）**：\n   - 百度千帆提供多种预训练模型，如ERNIE Bot、文心一言（Wenxin Yiyi）等，用户可以直接调用这些模型进行自然语言处理、文本生成、对话理解等任务，无需从零开始训练模型。\n\n2. **模型训练与优化**：\n   - 提供模型训练平台，支持用户自定义数据集进行模型训练和微调，帮助用户根据具体业务需求优化模型性能。\n\n3. **推理服务**：\n   - 支持模型的部署和推理服务，用户可以将训练好的模型部署为API服务，方便集成到各种应用场景中。\n\n4. **开发工具链**：\n   - 提供一系列开发工具，包括代码编辑器、调试工具、模型评估工具等，帮助开发者更高效地进行AI开发。\n\n5. **行业解决方案**：\n   - 针对不同行业（如金融、医疗、教育、制造业等）提供定制化的人工智能解决方案，帮助企业实现智能化升级。\n\n6. **开放生态**：\n   - 百度千帆致力于构建开放的AI生态，与开发者、企业和研究机构合作，推动人工智能技术的发展和应用。\n\n### 百度千帆的应用场景：\n\n- **智能客服**：通过自然语言处理技术，实现智能问答和对话理解。\n- **内容生成**：如文章、报告、营销文案等自动生成。\n- **数据分析与预测**：利用机器学习模型进行数据挖掘和预测分析。\n- **图像识别与处理**：如人脸识别、图像分类、目标检测等。\n- **语音识别与合成**：支持语音转文字、文字转语音等功能。\n\n### 百度千帆的发展目标：\n\n百度千帆的目标是降低人工智能的使用门槛，让更多的企业和开发者能够轻松地使用AI技术，推动AI技术在各个行业的广泛应用和深度融合。\n\n如需了解更多关于百度千帆的详细信息，可以访问百度AI开放平台官网或相关技术文档。"
                }
            ]
        }
    ],
    "usage": {
        "input_tokens": 24,
        "output_tokens": 482,
        "output_tokens_details": {
            "reasoning_tokens": 0
        },
        "total_tokens": 506
    }
}
```

JSON

复制

```
{
    "error": {
        "code": "invalid_request",
        "message": "response id resp-abc123 not found",
        "param": "response_id",
        "type": "invalid_request_error"
    },
    "id": "as-***zbwsx"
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
