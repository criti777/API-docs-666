# 官方 API 文档采集基线

采集批次：20261203T091458Z-47074113875-1；完成时间：2026-12-03T09:15:50.417099+00:00

本报告只说明官方来源及采集状态，不判断厂商协议兼容性。fetched 表示正文通过基础检测，不等于完整性已经人工核验。

| 厂商 | Chat | Anthropic | Responses |
|---|---|---|---|
| 华为云 MaaS | 0/2 页已抓取；存在待核验项 | 0/1 页已抓取；存在待核验项 | 未定位明确文档；存在待核验项 |
| 火山方舟 | 1/1 页已抓取 | 2/2 页已抓取 | 9/9 页已抓取 |
| DeepSeek | 5/5 页已抓取 | 2/2 页已抓取 | 2/2 页已抓取 |
| 智谱开放平台 | 2/2 页已抓取 | 1/1 页已抓取；存在待核验项 | 5/5 页已抓取 |
| 阿里云百炼 | 1/1 页已抓取 | 1/1 页已抓取 | 5/5 页已抓取 |
| 百度千帆 | 2/2 页已抓取 | 2/2 页已抓取；存在待核验项 | 11/11 页已抓取 |
| 天翼云星辰TokenHub | 2/2 页已抓取 | 2/2 页已抓取 | 2/2 页已抓取 |
| 硅基流动 | 1/1 页已抓取；存在待核验项 | 1/1 页已抓取；存在待核验项 | 未定位明确文档；存在待核验项 |

## 华为云 MaaS

| 协议 | 页面 | 角色 / 变体 | 状态 | 官方 URL |
|---|---|---|---|---|
| chat | v2-reference | api_reference / maas-v2 | failed | [官方页面](https://support.huaweicloud.com/model-call-maas/model-call-019.html) |
| chat | openai-reference | api_reference / openai-compatible | failed | [官方页面](https://support.huaweicloud.com/model-call-maas/model-call-021.html) |
| anthropic | messages-reference | api_reference / default | failed | [官方页面](https://support.huaweicloud.com/model-call-maas/model-call-022.html) |

## 火山方舟

| 协议 | 页面 | 角色 / 变体 | 状态 | 官方 URL |
|---|---|---|---|---|
| chat | chat-api | api_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/chat-api?lang=zh) |
| anthropic | messages-api | api_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/messages-api?lang=zh) |
| anthropic | messages-count-tokens-api | api_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/messages-count-tokens-api?lang=zh) |
| responses | create-model-responses-api | api_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/create-model-responses-api?lang=zh) |
| responses | list-model-responses-api | api_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/list-model-responses-api?lang=zh) |
| responses | get-response-context-api | api_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/get-response-context-api?lang=zh) |
| responses | delete-model-responses-api | api_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/delete-model-responses-api?lang=zh) |
| responses | response-lifecycle | streaming_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/response-lifecycle?lang=zh) |
| responses | output-and-text | streaming_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/output-and-text?lang=zh) |
| responses | streaming-responses-tools | streaming_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/streaming-responses-tools?lang=zh) |
| responses | audio-and-errors | streaming_reference / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/audio-and-errors?lang=zh) |
| responses | migration-guide | compatibility_guide / default | fetched | [官方页面](https://docs.volcengine.com/docs/ark/responses-api-migration?lang=zh) |

## DeepSeek

| 协议 | 页面 | 角色 / 变体 | 状态 | 官方 URL |
|---|---|---|---|---|
| chat | reference | api_reference / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion/) |
| responses | reference | api_reference / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/api/create-response/) |
| anthropic | reference | api_reference / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/api/create-message/) |
| responses | compatibility-guide | compatibility_guide / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/guides/responses_api/) |
| anthropic | compatibility-guide | compatibility_guide / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api/) |
| chat | thinking_mode | capability_guide / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode/) |
| chat | tool_calls | capability_guide / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/guides/tool_calls/) |
| chat | json_mode | capability_guide / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/guides/json_mode/) |
| chat | kv_cache | capability_guide / default | fetched | [官方页面](https://api-docs.deepseek.com/zh-cn/guides/kv_cache/) |

## 智谱开放平台

| 协议 | 页面 | 角色 / 变体 | 状态 | 官方 URL |
|---|---|---|---|---|
| chat | compatibility-guide | compatibility_guide / default | fetched | [官方页面](https://docs.bigmodel.cn/cn/guide/develop/openai/introduction) |
| anthropic | compatibility-guide | compatibility_guide / default | fetched | [官方页面](https://docs.bigmodel.cn/cn/guide/develop/claude/introduction) |
| responses | compatibility-guide | compatibility_guide / default | fetched | [官方页面](https://docs.bigmodel.cn/cn/guide/develop/responses/introduction) |
| chat | reference | api_reference / default | fetched | [官方页面](https://docs.bigmodel.cn/api-reference/模型-api/对话补全) |
| responses | create | api_reference / default | fetched | [官方页面](https://docs.bigmodel.cn/api-reference/response/创建-response) |
| responses | retrieve | api_reference / default | fetched | [官方页面](https://docs.bigmodel.cn/api-reference/response/查询-response) |
| responses | input-items | api_reference / default | fetched | [官方页面](https://docs.bigmodel.cn/api-reference/response/查询输入项列表) |
| responses | delete | api_reference / default | fetched | [官方页面](https://docs.bigmodel.cn/api-reference/response/删除-response) |

## 阿里云百炼

| 协议 | 页面 | 角色 / 变体 | 状态 | 官方 URL |
|---|---|---|---|---|
| chat | qwen-api-via-openai-chat-completions | api_reference / default | fetched | [官方页面](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-chat-completions) |
| anthropic | anthropic-api-messages | api_reference / default | fetched | [官方页面](https://help.aliyun.com/zh/model-studio/anthropic-api-messages) |
| responses | qwen-api-via-openai-responses | api_reference / default | fetched | [官方页面](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-responses) |
| responses | retrieve-a-response | api_reference / default | fetched | [官方页面](https://help.aliyun.com/zh/model-studio/retrieve-a-response) |
| responses | delete-a-response | api_reference / default | fetched | [官方页面](https://help.aliyun.com/zh/model-studio/delete-a-response) |
| responses | list-input-items | api_reference / default | fetched | [官方页面](https://help.aliyun.com/zh/model-studio/list-input-items) |
| responses | compatibility-guide | compatibility_guide / default | fetched | [官方页面](https://help.aliyun.com/zh/model-studio/compatibility-with-openai-responses-api) |

## 百度千帆

| 协议 | 页面 | 角色 / 变体 | 状态 | 官方 URL |
|---|---|---|---|---|
| chat | text-reference | api_reference / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/wmwbl48n4) |
| chat | vision-reference | api_reference / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/ymwbl48ky) |
| responses | create | api_reference / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/dmwbl48vd) |
| responses | response-object | api_reference / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/pmwbl48ta) |
| responses | retrieve | api_reference / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/tmwbl48q1) |
| responses | input-items | api_reference / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/emwbl4911) |
| responses | delete | api_reference / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/Ymwbl48ru) |
| responses | streaming | streaming_reference / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk) |
| responses | candidate-create-a | candidate / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/omwbqlrbd) |
| responses | candidate-create-b | candidate / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/Pmwbk7e69) |
| responses | candidate-object | candidate / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/6mwbqlfvg) |
| responses | candidate-stream | candidate / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-api/s/smwbqlg4b) |
| anthropic | intl-compatibility-guide | candidate / default | fetched | [官方页面](https://intl.cloud.baidu.com/en/doc/qianfan/s/tmv7krpfw) |
| anthropic | cn-compatibility-guide | compatibility_guide / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-docs/s/6mh3e6gjp) |
| responses | usage-guide | compatibility_guide / default | fetched | [官方页面](https://cloud.baidu.com/doc/qianfan-docs/s/4mi400l1m) |

## 天翼云星辰TokenHub

| 协议 | 页面 | 角色 / 变体 | 状态 | 官方 URL |
|---|---|---|---|---|
| chat | reference | api_reference / default | fetched | [官方页面](https://www.ctyun.cn/document/11061839/11099156) |
| anthropic | reference | api_reference / default | fetched | [官方页面](https://www.ctyun.cn/document/11061839/11099117) |
| responses | reference | api_reference / default | fetched | [官方页面](https://www.ctyun.cn/document/11061839/11101268) |
| chat | errors | error_reference / default | fetched | [官方页面](https://www.ctyun.cn/document/11061839/11099345) |
| anthropic | errors | error_reference / default | fetched | [官方页面](https://www.ctyun.cn/document/11061839/11099345) |
| responses | errors | error_reference / default | fetched | [官方页面](https://www.ctyun.cn/document/11061839/11099345) |

## 硅基流动

| 协议 | 页面 | 角色 / 变体 | 状态 | 官方 URL |
|---|---|---|---|---|
| chat | reference | api_reference / default | fetched | [官方页面](https://api-docs.siliconflow.cn/docs/api/chat-completions-post) |
| anthropic | reference | api_reference / default | fetched | [官方页面](https://api-docs.siliconflow.cn/docs/api/messages-post) |

## 待确认与范围说明

- 华为云 MaaS / responses：已查中国站MaaS API概览及官方站点搜索，未找到明确Responses API入口；普通HTTP Responses说明不算此协议。
- 智谱开放平台 / anthropic：已确认Claude兼容指南；本轮官方索引未见独立的Messages完整字段参考，不套用Anthropic原厂字段。
- 百度千帆 / anthropic：中国站兼容指南已定位；尚未定位独立的完整Messages字段参考。国际站单独保留，不替代中国站。
- 硅基流动 / responses：检查当前官方API目录及官方域名搜索，暂未找到Responses接口参考；不等于不支持。
- 硅基流动 / chat：静态正文含未加载的嵌套数组schema；原始HTML保留，但需展开或官方schema补采，不能作为完整字段基线。
- 硅基流动 / anthropic：静态正文含未加载的嵌套数组schema；原始HTML保留，但需展开或官方schema补采，不能作为完整字段基线。
- 华为云 MaaS / chat：实时HTTP及浏览器返回403；已保存官方网页阅读服务的完整分段正文，但缓存时效未知。
- 华为云 MaaS / anthropic：实时HTTP及浏览器返回403；已保存官方网页阅读服务的完整分段正文，但缓存时效未知。
- 排除：huawei / maas-v1：用户明确排除拟废弃V1，保留V2/OpenAI。

## 交给第二个 skill 的文件

`manifest.json` 是入口。读取其中的 source_id、variant、role、scope、locale、body_path、哈希、抓取状态、review_status 和 gaps，再读取对应正文。未抓取成功、候选来源和未完成完整性复核的项目必须显式处理，不能推断为不支持。
