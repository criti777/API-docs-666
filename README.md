# API-docs-666：官方 API 文档采集

使用 `collect-model-api-docs` 采集八家厂商的 Chat、Anthropic、Responses 官方文档。仓库中的 Skill 与本地最新版一致：只按确认的 URL 下载正文，输出 Markdown 和采集结果；跨批次差异及跨厂商字段比较交给下一阶段。

- [Skill 使用说明](skills/collect-model-api-docs/SKILL.md)
- [唯一采集配置 sources.json](skills/collect-model-api-docs/references/sources.json)
- [输出契约 v3](skills/collect-model-api-docs/references/contract.md)

## 运行

需要 Python 3.11+ 和可访问官方文档站的网络，不需要模型 API Key。建议先激活 Python 虚拟环境。

```bash
python -m pip install -r requirements.txt
python skills/collect-model-api-docs/scripts/collect.py --output output/new-run
```

输出目录必须不存在。可选参数：`--registry <配置文件>`、`--workers 4`、`--timeout 30`。退出码 `0` 表示登记来源全部成功；`2` 表示有页面失败，结果仍已保存。成功不代表字段完整性已经审核。

## 范围与输出

| 厂商 | 登记份数 | 采集方式与范围 |
|---|---:|---|
| 华为云 | 4 | 官方 MD；Chat V2/OpenAI 两个版本、Anthropic、Responses，排除 V1 |
| 火山方舟 | 12 | 官方 MD |
| DeepSeek | 7 | 官方 MD；两个公共指南仅存 common |
| 智谱 | 8 | 官方 MD，不额外下载 OpenAPI JSON |
| 百炼 | 7 | 官方 MD |
| 百度 | 8 | HTML；Chat 1 份、Responses 7 份 |
| 天翼云 | 4 | HTML；三个协议参考及一份 common 错误说明 |
| 硅基流动 | 2 | HTML；嵌套字段缺口明确记录 |

共 52 条来源。百度 Anthropic、硅基 Responses 保留空目录和缺口说明，不据此判定“不支持”。华为等来源访问失败时保留 URL 和失败原因，不用旧正文替代。

每批只有两份总文件及正文目录：

| 路径 | 内容 |
|---|---|
| `manifest.json` | 来源、成功/失败、正文路径与哈希、时间、警告及缺口 |
| `report.md` | 人可读的采集报告 |
| `<厂商>/{chat,anthropic,responses}/*.md` | 协议正文 |
| `<厂商>/common/*.md` | 公共正文，通过 applies_to 关联协议 |

不生成单篇 meta、协议 index、原始网页或 schema 副本。公开输出会过滤邮箱和敏感 URL 查询值。打包整个批次时须保留空目录。

## GitHub 自动运行

[现有工作流](.github/workflows/collect.yml) 每天北京时间 08:17 触发，也支持在 Actions 手动运行。仓库入口为：

```bash
python scripts/run_daily.py
```

默认保存到 `state/runs/<run-id>/`，`state/latest.json` 指向最近完成的批次。可用 `--state-dir`、`--run-id`、`--registry`、`--workers`、`--timeout` 调整。此入口只负责调用同一个 v3 采集器、保存批次和更新指针，不再执行旧版差异检测、审核或基线导入。旧参数 `--seed`、`--no-seed`、`--include-raw` 已移除。

云端结果继续保存在 [snapshots 分支](https://github.com/criti777/API-docs-666/tree/snapshots)，每轮另保留下载归档。有页面失败时仍保存报告，工作流显示失败以提示查看原因。

`baselines/` 和 snapshots 中既有批次保留原样，它们可能使用旧输出格式。[旧入口清单](OFFICIAL_DOC_URLS.md)及 [旧来源说明](docs/official-sources.md)仅供历史参考；本轮采集以 sources.json 为准。

## 检查

```bash
python -m unittest discover -s tests -v
```

测试覆盖精简输出、公共文档只采一次、失败不复用正文、不可覆盖批次、公开脱敏和历史分支发布。
