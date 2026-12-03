# 百度 Responses：先读这份导航

本目录是 2026-12-03 的首批采集材料，共 11 篇正文、11 个同名元数据文件、1 个机器索引；这份 README 是后来补充的阅读导航。

## 正式参考与互补指南

| 阅读顺序 | 正文 | 内容 |
|---|---|---|
| 1 | [创建响应](create.md) | 请求字段及创建接口 |
| 2 | [响应对象](response-object.md) | Response 对象结构 |
| 3 | [流式响应](streaming.md) | 流式事件和字段 |
| 4 | [查询响应](retrieve.md) | 按 ID 查询 |
| 5 | [删除响应](delete.md) | 删除接口 |
| 6 | [输入项列表](input-items.md) | 响应上下文/输入项 |
| 7 | [使用指南](usage-guide.md) | 使用方法及适用限制 |

这七页是不同内容，不能只留下 create.md 就认为覆盖完整协议。

## 重复候选，仅用于追溯

| 文件 | 首批正文对应的主入口 |
|---|---|
| [candidate-create-a.md](candidate-create-a.md) | create.md |
| [candidate-create-b.md](candidate-create-b.md) | create.md |
| [candidate-object.md](candidate-object.md) | response-object.md |
| [candidate-stream.md](candidate-stream.md) | streaming.md |

首批核验时以上候选的正文与对应主入口一致。保留是为了记录官方多入口关系，阅读和字段抽取时不要重复计数。是否长期继续监测别名，属于来源策略，不能把过去的相同视为永远相同。

## JSON 文件做什么

每篇正文旁边的 `.meta.json` 记录 URL、抓取时间、角色、变体、正文哈希及审核状态；`index.json` 汇总本协议的来源和缺口。它们不是另外的接口文档，也不是字段级比较结果。

## 已确认的排版问题

此历史批次使用通用 HTML 转 Markdown，混入了“显示子属性/隐藏子属性”控件文字，嵌套字段层级也不够清晰。这是提取质量问题，不能当成已经审核通过的字段基线。

重新检查官网页面后发现其包含 `API_DOC_DATA` JSON，其中保留 requestParam、responseBody、oneOf/anyOf、properties、items、required 等结构。后续采集器应从官方结构化数据生成可读文档，保留页面补充说明，并以新提取器版本重新采集；本导航没有改写历史正文或宣称排版已修复。

全部厂商的地址见仓库根目录 [OFFICIAL_DOC_URLS.txt](../../../../OFFICIAL_DOC_URLS.txt)。
