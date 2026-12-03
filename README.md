# API-docs-666：八厂商三协议文档采集

这是两个阶段中的**第一个 skill**：找到官方 API 文档、保存可追溯的正文快照，检查网页正文相对上一轮有没有变化，为后续跨厂商字段比较提供输入。

覆盖华为云、火山方舟、DeepSeek、智谱、阿里云百炼、百度千帆、天翼云星辰 TokenHub、硅基流动；按 Chat Completions、Anthropic Messages、Responses API 三类整理。

第二个 skill 将独立消费这些材料，生成三份“**厂商为列、字段为行**”的比较文档。本仓库第一版不生成字段兼容性结论，不调用各厂商的模型推理接口。

## 先看什么

最新来源复核：八家来源均已核查下载方式，详情见下方Markdown清单；DeepSeek已按确认方案切换为7份官方MD和公共目录。initial按用户确认逐家更新，各页保留实际采集时间。

- [全部厂商的协议文档与官方 Markdown 入口](OFFICIAL_DOC_URLS.md)
- [百度 Responses 目录阅读导航](baselines/2026-12-03-initial/baidu/responses/README.md)

`state/` 是本地运行后生成的输出目录，已被 Git 忽略，所以刚 clone 的仓库里没有它。云端运行结果在独立的 `snapshots` 分支。

- [官方文档入口总表与已知问题](docs/official-sources.md)
- [当前基线页面记录及采集状态](baselines/2026-12-03-initial/source-review.md)
- [首批材料目录](baselines/2026-12-03-initial/)
- [Skill 的完整工作流程](skills/collect-model-api-docs/SKILL.md)
- [可维护的来源清单 sources.json](skills/collect-model-api-docs/references/sources.json)
- [给第二个 skill 的交接契约](skills/collect-model-api-docs/references/contract.md)
- [GitHub 自动采集](https://github.com/criti777/API-docs-666/actions/workflows/collect.yml)
- [自动采集历史 snapshots 分支](https://github.com/criti777/API-docs-666/tree/snapshots)（首次云端运行保存成功后出现）

## DeepSeek：三个协议目录＋公共目录

[查看实际下载的新结构样本](baselines/2026-12-03-initial/deepseek/README.md)。按用户要求直接更新initial中的DeepSeek，七份MD全部成功下载；其他厂商保留原采集结果。

| 目录 | 正文文件 |
|---|---|
| `deepseek/chat/` | `api.md` |
| `deepseek/anthropic/` | `api.md`、`compatibility.md` |
| `deepseek/responses/` | `api.md`、`compatibility.md` |
| `deepseek/common/` | `thinking-mode.md`、`tool-calls.md` |

公共指南只保存一份，三个协议的index.json引用其source_id。JSON输出和上下文缓存指南保留在sources.json的excluded_sources中，不参加常规采集。当前配置共53条活动来源，其中DeepSeek7条；initial现为53条活动来源记录，旧DeepSeek材料已替换。其他厂商的新MD入口仍待逐家确认接入。

新批次采用交接格式v2，支持common/applies_to；历史v1仍可校验和用作差异基线。公共文档变化时，changes.json列出affected_protocols，供第二个skill判断重查范围。

## 两种运行方式

### 在自己的电脑或服务器运行

需要 Python 3.11+、Git，以及能够访问厂商公开文档网站的网络。不需要大模型 API Key 或付费推理账号。

```bash
git clone https://github.com/criti777/API-docs-666.git
cd API-docs-666
python -m venv .venv
```

激活虚拟环境：macOS / Linux 用 `source .venv/bin/activate`，Windows PowerShell 用 `.venv\Scripts\Activate.ps1`。之后安装一次依赖：

```bash
python -m pip install -r requirements.txt
```

以后每次只运行：

```bash
python scripts/run_daily.py
```

默认向本地 `state/` 写入新批次，不向 GitHub 上传。第一次以仓库附带的首批材料作基线，之后自动读取 `state/latest.json` 追踪上一轮。保留整个 `state/`，不要每天删掉重建。

定制目录或只建立全新基线：

```bash
python scripts/run_daily.py --state-dir /your/data/api-docs
python scripts/run_daily.py --state-dir /your/data/new-baseline --no-seed
```

Windows 请换成自己的目录路径。`--run-id` 可自定义批次名，已存在的批次不能覆盖。`--registry` 可指向自己的来源清单；默认并发 4、每次请求超时 30 秒，可用 `--workers` 和 `--timeout` 调整。

退出码：`0` 表示所有已登记页面均取得正文；`2` 表示存在抓取失败但本轮结果已经保存；其他非零值表示流程异常，应查看日志。**退出码 0 仍不代表字段完整性已经审核通过。**

### 直接让 GitHub 执行

[Collect official API docs](.github/workflows/collect.yml) 支持：

1. 每天北京时间 **08:17** 触发（cron 为 UTC 00:17）。这是首版默认值，可以改。
2. 在 Actions 页面选择此工作流，再点 **Run workflow** 手动运行。
3. 向 `main` 提交该工作流文件变更时执行，便于验证流程。

公开快照只保存净化后的正文、来源、时间和哈希，不发布完整原始 HTML、网页脚本或阅读服务原始转储；邮箱及敏感 URL 查询值会脱敏。固定来源采集无需配置额外 Secret，保存结果使用 GitHub 自动提供的 `GITHUB_TOKEN`，工作流仅申请仓库内容写入权限。代码位于 `main`；完整采集批次、`latest.json` 和运行报告写入独立的 `snapshots` 分支。

单页失败不阻断其他页；结果仍保存到历史分支，同时工作流显示失败，提醒查看缺口。每轮另上传一个仅含**当轮目录**的 Actions artifact，保留 30 天，用于下载或保存失败后的恢复；跨轮引用需要结合 snapshots 历史读取。写分支失败也尽量留下 artifact。

Fork 后可手动运行。定时任务有仓库名保护条件；想让自己的 Fork 每天运行，需要在 `collect.yml` 中修改该条件，并启用 Actions、允许该工作流写入仓库。如果组织策略或分支规则禁止写入，日志会报错，需要仓库管理员调整；不会强推绕过限制。

GitHub 定时触发可能延迟，不是严格的准点服务。公开仓库长期无活动也可能暂停定时任务；需要关注 Actions 状态。参考 [GitHub schedule 官方说明](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)。

## 每次执行会得到什么

| 文件或目录 | 用途 |
|---|---|
| `state/latest.json` | 最近一次完成批次的入口、成功与失败数量；可能含单页失败 |
| `state/runs/<run-id>/manifest.json` | 本轮来源、状态、证据路径、哈希、上一轮引用；第二个 skill 的唯一入口 |
| `state/runs/<run-id>/changes.md` | 人看的正文变化摘要 |
| `state/runs/<run-id>/changes.json` | 程序可读的变化状态 |
| `state/runs/<run-id>/diffs/*.diff` | 发生变化的正文逐行差异；不直接判定字段语义 |
| `state/runs/<run-id>/source-review.md` | 所有来源、抓取结果及已知缺口 |
| `state/runs/<run-id>/<vendor>/<protocol>/*.md` | 提取后的文档正文，一页一个文件 |
| 同目录 `*.meta.json`、`index.json` | 每页证据与该厂商该协议的覆盖情况 |
| 原始响应哈希 | 记录在元数据中；公开快照不附带原始网页字节 |

GitHub 的 `snapshots` 分支根目录对应这里的 `state/`。例如华为材料在 `runs/<run-id>/huawei/chat/`，其中同时保留 `v2-reference.md` 和 `openai-reference.md`。DeepSeek Responses 下保留接口参考及兼容指南：它们互补，不能任选一篇代替另一篇。

每天使用新批次，旧批次不覆盖。首次运行没有旧正文时标 `baseline`。某页连续失败后恢复，会与最近成功正文比较，并标 `previous_check_failed`；这时不能说是“今天相对昨天”的差异。清单删除某个 URL 只表示来源配置调整，不表示官网删除了页面。

### 变化状态如何解释

| 状态 | 含义 |
|---|---|
| `baseline` | 没有可比较的旧正文，建立基线 |
| `unchanged` | 同来源、同提取器版本下的正文哈希相同 |
| `content_changed` | 正文变化；另输出逐行 diff，具体含义由第二个 skill 判断 |
| `unknown_fetch_failed` | 本轮失败，不能判断是否变化 |
| `unknown_normalizer_changed` | 提取器版本变化，需要统一重处理后再比 |
| `source_changed_review_required` | 实际获取地址变化，需要确认迁移或版本关系 |

`fetch_status`、`freshness`、`review_status`、`comparison_ready` 是不同维度。HTTP 200、缓存文本、部分字段可读，都不能直接推出“当天完整文档已抓齐”。

## 一次完整流程

1. **来源发现与审核**：AI 或人工核对官方目录、参考页、兼容指南、流式/错误页，维护来源清单及页面关系。新入口和争议项在这里处理。
2. **自动抓取**：脚本并发访问清单中的官方地址，提取正文并保留参数表、代码，保存来源、时间和原始响应哈希。公开模式不保存网页脚本等原始内部材料。
3. **基础检查**：检查正文选择器、最小长度、必要标记、文件和 SHA-256；检查失败明确记录，不当成空文档。
4. **正文变化检测**：与上一轮或最近成功快照比较；保存本轮报告、逐行 diff 和所有新快照。
5. **完整性复核**：对懒加载参数、别名、地区版本、指南互补和冲突做 AI / 人工复核。默认不自动授予 `comparison_ready=true`。
6. **交接**：第二个 skill 验证 `manifest.json`，根据证据、适用范围和审核状态抽取字段，更新三个跨厂商对比文档。

**每天的 GitHub 工作流自动执行第 2–4 步。** 第 1、5 步由 skill 指导 AI / 人工完成，第一版没有集成无人值守的 AI 搜索、浏览器展开或字段完整性裁判。因此它能全自动采集“已知来源”，还不能保证全自动发现并补齐官网所有变化。

## 首批材料的真实状态

首批日期为 2026-12-03，共 62 个页面记录，8 × 3 个厂商/协议目录槽位。页面数包含补充指南、公共错误页、候选别名，不等于 62 个独立 API。

| 项目 | 状态与处理 |
|---|---|
| 59 份正文 | 通过直接 HTTP 取得；仍需字段完整性复核 |
| 华为 3 份核心正文 | 实时请求遇到 403；通过网页阅读服务分段取得，标 `cached_unknown`，不能证明当天未变。无人值守脚本遇到 403 会记录失败，不拿旧缓存充当新抓取 |
| 华为 Chat | 保留 V2 与 OpenAI 兼容两个变体；按项目范围排除 V1 |
| 华为、硅基 Responses | 尚未定位明确官方协议参考，保留缺口；不等于“不支持” |
| 硅基 Chat / Messages | 部分嵌套 Array Item 没有在静态 HTML 中加载；正文为英文，标部分缺失 |
| 智谱、百度 Anthropic | 已有官方兼容指南；完整 Messages 字段参考仍待核验 |
| 百度 Responses 的 4 个同名候选 | 首批正文与主入口一致，标别名并保留证据 |

完整说明见 [来源判断](skills/collect-model-api-docs/references/source-decisions.md)。这些记录有核验日期，不是永远不变的结论。首批所有页面均未认证为完整字段比较输入。

## 维护来源与后续扩展

修改 `skills/collect-model-api-docs/references/sources.json`：稳定保留 `source_id`；迁移 URL 时更新来源说明，不要另建同义 ID 丢掉历史。区分 `variant`（接口变体）、`role`（参考/指南/流式/错误等）、`relationship`（互补/候选/别名）、地区、语言和模型适用范围。

默认运行采用公开模式。只有在私有本地目录需要原始响应时才使用 `--include-raw`；这类批次不得通过本仓库发布脚本上传。公开版无法直接从原始网页重跑提取，需要重新抓取。

对提取逻辑的修改必须更新 `collect.py` 的 `VERSION`，避免把提取器变化当成官网更新。依赖固定版本；升级解析依赖也需要评估是否改变正文。人工补采或审核使用 `scripts/review.py` 的流程，并保留实际获取方式和时效；已经交付的历史批次不要原地重写。

运行检查：

```bash
python -m unittest discover -s tests -v
python skills/collect-model-api-docs/scripts/validate_baseline.py baselines/2026-12-03-initial/manifest.json
```

首版覆盖跨天变化、连续失败后恢复、重复输出拒绝、哈希篡改、已知字段缺口、提取器/地址变化和历史分支读写等测试。CI 在 `main` 的 push / PR 上运行，不对 PR 执行有写权限的采集。

后续要一起确定的产品选择：是否补上 AI 自动发现与复核；如何解决华为访问限制和动态字段补采；历史快照保留多久及何时迁移到对象存储；第二个 skill 的字段定义和审核标准。现在先完整保留历史，后续仓库体积会随采集增长，不自动删除旧批次。

厂商原始文档及标识的权利归原权利人；本仓库保存官方来源链接、抓取时间和证据，不代表任何厂商的兼容性承诺。

## 公开材料规则

首次发布前，完整网页 HTML 的上传被自动审查阻止，原因是页面内部包含脚本、元数据和疑似签名资源链接。当前版本已改为发布净化正文与来源证据；原始响应只保留哈希。这个取舍也用于每日工作流和 artifact，避免后续运行重新发布同类内容。正文脱敏规则属于提取器版本的一部分，跨版本不直接判定官网变化。
