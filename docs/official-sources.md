# 八厂商三协议官方文档入口与采集审核

核验日期：2026-12-03（北京时间）

**本轮交付是来源清单和采集基线首版，不是厂商兼容性结论。** 共保存62个页面记录：59份通过实时HTTP取得正文，3份华为页面通过网页阅读服务分段取得，缓存时效未知。硅基两页的静态正文缺少部分懒加载嵌套schema。公开版保存净化后的页面正文、来源、哈希、别名和限制；原始网页及阅读服务转储不公开。尚未把所有页面标为字段完整性审核通过。

## 主入口

| 厂商 | Chat Completions | Anthropic Messages | Responses API |
|---|---|---|---|
| 华为云 MaaS | [V2](https://support.huaweicloud.com/model-call-maas/model-call-019.html)<br>[OpenAI兼容](https://support.huaweicloud.com/model-call-maas/model-call-021.html) | [Messages](https://support.huaweicloud.com/model-call-maas/model-call-022.html) | 本轮未找到明确官方协议文档（不等于不支持） |
| 火山方舟 | [Chat API](https://docs.volcengine.com/docs/ark/chat-api?lang=zh) | [Messages](https://docs.volcengine.com/docs/ark/messages-api?lang=zh) | [创建Response](https://docs.volcengine.com/docs/ark/create-model-responses-api?lang=zh) |
| DeepSeek | [Chat API](https://api-docs.deepseek.com/zh-cn/api/create-chat-completion/) | [Messages参考](https://api-docs.deepseek.com/zh-cn/api/create-message/)<br>[兼容指南](https://api-docs.deepseek.com/zh-cn/guides/anthropic_api/) | [Responses参考](https://api-docs.deepseek.com/zh-cn/api/create-response/)<br>[兼容指南](https://api-docs.deepseek.com/zh-cn/guides/responses_api/) |
| 智谱 | [对话补全](https://docs.bigmodel.cn/api-reference/模型-api/对话补全)<br>[OpenAI兼容](https://docs.bigmodel.cn/cn/guide/develop/openai/introduction) | [Claude兼容指南](https://docs.bigmodel.cn/cn/guide/develop/claude/introduction) | [创建Response](https://docs.bigmodel.cn/api-reference/response/创建-response)<br>[兼容指南](https://docs.bigmodel.cn/cn/guide/develop/responses/introduction) |
| 阿里云百炼 | [Chat](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-chat-completions) | [Messages](https://help.aliyun.com/zh/model-studio/anthropic-api-messages) | [创建响应](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-responses)<br>[兼容指南](https://help.aliyun.com/zh/model-studio/compatibility-with-openai-responses-api) |
| 百度千帆 | [文本生成](https://cloud.baidu.com/doc/qianfan-api/s/wmwbl48n4)<br>[视觉理解](https://cloud.baidu.com/doc/qianfan-api/s/ymwbl48ky) | [中国站兼容指南](https://cloud.baidu.com/doc/qianfan-docs/s/6mh3e6gjp) | [创建响应](https://cloud.baidu.com/doc/qianfan-api/s/dmwbl48vd)<br>[响应对象](https://cloud.baidu.com/doc/qianfan-api/s/pmwbl48ta)<br>[流式响应](https://cloud.baidu.com/doc/qianfan-api/s/mmwbl48xk)<br>[使用指南](https://cloud.baidu.com/doc/qianfan-docs/s/4mi400l1m) |
| 天翼云星辰TokenHub | [Chat](https://www.ctyun.cn/document/11061839/11099156) | [Messages](https://www.ctyun.cn/document/11061839/11099117) | [Responses](https://www.ctyun.cn/document/11061839/11101268) |
| 硅基流动 | [Chat](https://api-docs.siliconflow.cn/docs/api/chat-completions-post) | [Messages](https://api-docs.siliconflow.cn/docs/api/messages-post) | 本轮未找到明确官方协议文档（不等于不支持） |

## 来源选择已经解决的歧义

- 华为Chat：V2和OpenAI兼容为两套接口变体，分别保留；V1按用户要求排除。
- DeepSeek Responses：接口参考明确链接指南，指南含兼容性说明；两个页面互补，同时保留。Messages也保留参考＋指南。
- 百度Responses：从当前官方目录选主入口，搜索发现的4个同名候选与对应主入口正文哈希一致，标为alias保留，不重复解释。
- 天翼云：官网当前产品为星辰TokenHub运营服务平台；三协议页位于同一产品目录。不混用旧一站式智算平台文档，也不把智能路由局部限制扩大为全平台限制。
- 智谱：仅使用docs.bigmodel.cn官方文档，已排除名称相近的第三方BigModel.io。

## 必须保留的待补项

| 项目 | 当前情况 | 后续处理 |
|---|---|---|
| 华为三份核心页 | URL和正文可核对；实时下载403，备用阅读服务缓存时间未知 | 取得可实时访问的官方网页/导出后重新采集；备用快照不能证明当天未变 |
| 华为Responses、硅基Responses | 当前目录及官方站点搜索未找到明确入口 | 保留not_found状态，后续重新发现；不要填“不支持” |
| 硅基Chat、Messages | 主页面正文已保存；静态正文的部分嵌套Array Item未加载 | 浏览器展开或获取官方schema；补齐前不可作为完整字段输入 |
| 智谱、百度Anthropic | 已找到官方兼容指南 | 独立完整Messages字段参考仍待核验；不借原厂参数补齐 |
| 各家补充功能页 | 当前已抓核心参考、关键兼容页及部分响应/流式/错误页 | manifest保存正文链接；对影响字段解释的模型限制、缓存、工具等页继续审核范围，不声称全站穷尽 |

## 目录与交接

打开 [首批材料目录](../baselines/2026-12-03-initial/) 后，每个厂商目录都有chat、anthropic、responses三个子目录；一个协议可以有多份正文。最外层manifest.json是第二个skill的入口。

| 文件 | 用途 |
|---|---|
| manifest.json | 本批次来源集合、版本、页面状态、路径、哈希及限制 |
| source-review.md | 按厂商列出的全部62条URL及采集状态 |
| 各协议/index.json | 24个厂商协议槽位的覆盖状态与缺口 |
| 各页面.md | 实际抓到的正文；不使用AI改写替代 |
| 各页面.meta.json | 来源、页面角色、接口变体、时间及提取方式 |
| 原始响应哈希 | 元数据保留哈希；公开版不附带原始网页或阅读转储 |

## 本轮验证

原始采集阶段已核对响应哈希；公开版已检查62条记录的正文哈希、元数据一致性及24个目录槽位。采集脚本已用本地样例验证首次/未变/变化、失败恢复、重复路径拒绝、备用导入和归一化版本变化。文件完整性验证不等于官方字段覆盖率验证。

首个skill负责来源发现与采集；第二个skill以后根据这些输入生成三份“厂商为列、字段为行”的比较文档。本轮没有生成字段兼容性结论；仓库日常调度见README。
