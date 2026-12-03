DELETE https://ark.cn-beijing.volces.com/api/v3/responses/{responseId}

本文介绍如何删除指定 ID 的 Response。

## 鉴权

本接口支持鉴权方式如下，详情请参见 [Base URL 及鉴权](https://ark.volcengine.com/region:cn-beijing/docs/base-url-and-authentication)。

- API Key 鉴权，请在 [API Key 管理](https://ark.volcengine.com/region:cn-beijing/apiKey) 页面，获取长效 API Key。



## 请求参数

### Path 参数

responseId string 必选 | Response ID

要删除的 Response ID





## 响应参数

deleted boolean | 是否删除成功

取值范围：

- true：删除成功。

- false：未删除成功



id string | Response ID

被删除的 Response ID



object string | 对象类型

固定为 response





删除请求

发起调试等同于请求真实调用，可能产生云产品费用，请谨慎操作！

Request

cURL

```
RESP_ID="your_response_id"
curl -X DELETE "https://ark.cn-beijing.volces.com/api/v3/responses/$RESP_ID" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $ARK_API_KEY"
```

立即调试

Response

```
{
  "id": "resp_0217******",
  "object": "response",
  "deleted": true
}
```
