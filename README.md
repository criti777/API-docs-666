# API-docs-666：官方 API 文档采集 Skill

按确认的官方 URL 采集八家厂商的 Chat、Anthropic、Responses 文档，输出 Markdown 正文、采集状态及已知缺口。

- [可独立分享的 Skill](skills/collect-model-api-docs/)
- [当前官方来源清单](OFFICIAL_DOC_URLS.md)
- [唯一采集配置](skills/collect-model-api-docs/references/sources.json)
- [输出契约](skills/collect-model-api-docs/references/contract.md)

## 获取与运行

分享时提供完整的 `skills/collect-model-api-docs/` 文件夹即可。它包含说明、来源配置、采集代码和依赖，不依赖仓库外层的测试或历史结果。

需要 Python 3.11+ 和能访问官方文档站的网络，无需模型 API Key。建议在虚拟环境中安装依赖。

从仓库根目录执行：

```bash
python -m pip install -r requirements.txt
python skills/collect-model-api-docs/scripts/collect.py
```

默认在执行命令时所在目录下，按东八区（UTC+08:00）启动时间创建 `YYYYMMDDHHmm/`，不受电脑或服务器时区影响。例如北京时间 2026 年 12 月 4 日 09:35 运行，结果保存在 `./202612040935/`，不会自动上传 GitHub。

也可以通过 `--output results/run-001` 指定相对路径或传入绝对路径。同一分钟重复运行且目录已存在时，程序报错；可指定新路径或下一分钟再运行，不会覆盖旧结果。

只下载 Skill 的使用者，在该文件夹内执行：

```bash
python -m pip install -r scripts/requirements.txt
python scripts/collect.py
```

可选参数：`--output <输出目录>`、`--registry <配置文件>`、`--workers 4`、`--timeout 30`。退出码 0 表示登记来源全部下载成功；2 表示部分失败但结果已保存。下载成功不代表逐字段完整性已审核。

## 输出内容

| 路径 | 内容 |
|---|---|
| `manifest.json` | 本批次来源、状态、正文路径、哈希和缺口 |
| `report.md` | 人可读的成功、失败和警告报告 |
| `<厂商>/{chat,anthropic,responses}/*.md` | 协议正文 |
| `<厂商>/common/*.md` | 公共正文，通过 applies_to 关联协议 |

当前登记 51 条来源。智谱 Anthropic 兼容指南不是完整 Messages 字段规范，明确不采集。无合适采集入口的协议保留空目录和缺口说明；下载失败不会复用旧正文。公开输出过滤邮箱和敏感 URL 查询值，不保留原始网页、单篇 meta 或协议 index。硅基两页会从页面内嵌数据还原当前接口的折叠内容，并把请求 Schema 保留在同一 Markdown 中；不输出网站导航、站点配置或网页脚本。打包结果时保留空目录。

## 仓库结构与维护

| 路径 | 用途 |
|---|---|
| `skills/` | 可分享、独立运行的 Skill |
| `OFFICIAL_DOC_URLS.md` | 根据 Skill 配置整理的可读来源清单 |
| `tests/` | 直接验证 Skill 采集、失败处理及脱敏行为 |
| `.github/workflows/ci.yml` | 提交代码后自动运行测试 |
| `requirements.txt` | 引用 Skill 的依赖清单 |

维护来源时先核对官方页面，再更新 Skill 的 `references/sources.json`，并同步本仓库的 `OFFICIAL_DOC_URLS.md`。后者不作为第二份采集配置。

运行测试：

```bash
python -m unittest discover -s tests -v
```

main 分支已移除每日采集、结果发布和旧版基线文件。GitHub Actions 现在只做代码检查，不再定时采集。

旧代码与历史基线完整保留在 [归档分支](https://github.com/criti777/API-docs-666/tree/archive-before-cleanup-20261203)；既有 [snapshots 分支](https://github.com/criti777/API-docs-666/tree/snapshots) 未修改。归档分支包含旧规则，仅作历史参考；当前运行请使用 main 中的 Skill。
