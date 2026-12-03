# 已核实的来源判断（2026-12-03）

- 华为云：MaaS标准API V2 `/model-call-maas/model-call-019.html` 和 OpenAI兼容 `/model-call-maas/model-call-021.html` 是不同接口变体，用户明确要求都保留。V1排除。Anthropic为 `model-call-022.html`。Responses暂未找到明确接口文档；英文API文档的“Responses”可能只是HTTP响应概念章节，不能算支持Responses API。中国站和国际站不要互换。
- DeepSeek：`api/create-response/` 明确链接 `guides/responses_api/` 并提示后者含完整参数兼容性表。两页互补。Messages同样有create-message和anthropic_api指南。完整参量需检查所有schema分支，不能只取默认展开部分。
- 智谱：以docs.bigmodel.cn及其llms.txt为准；官方索引提供.md地址、Responses创建/查询/删除/输入项页。Claude兼容指南存在，但不能用其接入示例冒充完整Messages字段参考。BigModel.io自述与智谱无关，禁止收作智谱官方来源。
- 百炼：Responses目录页不是参数页，应跟进创建/获取/删除/输入项列表。文档内指向的工具或缓存指南可能有额外约束，需按正文依赖继续核验。
- 火山：中文docs.volcengine.com/docs/ark下的chat-api、messages-api和create-model-responses-api为主参考；Responses流式事件另分生命周期、Output Item、工具事件、语音与错误。英文lang=en可能只显示空壳，优先lang=zh；console/ark别名页面与当前文档中心关系须实测，不凭URL去重。
- 百度：当前qianfan-api官方目录的Responses创建、对象、流式、查询、删除、上下文页分开；搜索还能发现若干同名官方旧/平行URL，先保留为candidate，比较正文、地区、目录和版本后再处理。中国站Anthropic指南已从开发指南目录定位：`https://cloud.baidu.com/doc/qianfan-docs/s/6mh3e6gjp`；Responses使用指南为`4mi400l1m`。本轮同名Responses候选与当前目录对应正文哈希一致，标alias并保留快照。国际站Anthropic指南不可替代中国站参考。
- 天翼云：官网星辰TokenHub运营服务平台（document/11061839）目录列出11099156 Chat、11099117 Messages、11101268 Responses；新版公共错误为11099345。不要把智能路由产品“不支持Responses”的局部限制推断为全平台不支持。旧一站式智算文档标有停止维护。
- 硅基流动：当前api-docs.siliconflow.cn/docs/api下有chat-completions-post和messages-post；旧docs.siliconflow.cn/readme.io页面只作为待核对别名。Responses明确入口暂未定位；不是“不支持”的结论。

这些是种子判断，每轮需要重新核验。保留发现日期、检索日志和官方页面证据。官方目录也可能遗漏入口；未找到时至少核查目录及官方站点搜索，并明确检索范围。

## 实际抓取检查

- 华为中国站本轮HTTP及浏览器403；网页阅读服务可分段读取。若走此备用路径，依行号连续采集到Total lines，记录所有分段，去掉正文外导航；标freshness=cached_unknown，不能称为实时基线。
- 硅基当前静态HTML中部分嵌套Array Item容器为空。保存原始HTML仍不等于已拿到这些字段，须官方schema或浏览器展开补采。将抓取状态与字段完整性分开；暂不把静态正文标comparison_ready。当前取得的API正文为英文，不冒充中文。
- 火山文档有`div[aria-hidden="true"][hidden="until-found"]`重复搜索副本。仅在检查每行文字都存在于保留DOM后移除这种副本；保留其他隐藏参数分支。不要全删button，button可能含模型页签或HTTP状态码。

## DeepSeek目录复核更新（2026-12-03）

用户确认保留7份活动MD，全部通过官方Markdown直接采集。Chat主参考、Anthropic主参考与兼容指南、Responses主参考与兼容指南分别放三个协议目录；thinking_mode、tool_calls跨协议，放common。JSON输出指南主要规则已被API参考覆盖，缓存机制暂不纳入字段对比，二者保留在excluded_sources。官方原文整份保存，不摘录、不合并；README说明额外信息所在，适用关系通过applies_to表达。
