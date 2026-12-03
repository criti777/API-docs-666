# Skill 1 → Skill 2 交接契约 v2.0

## 输入与目录

输入registry包含 schema_version、vendors、protocols、sources、gaps、exclusions。每个source至少有 source_id（永久稳定）、vendor、protocol、page_id、variant、url、role、relationship、locale、scope、official_evidence、review_status。可配置 fetch_urls（同一页面的官方表示）、selector、required_markers、min_chars、expected_content_type（配置时须匹配实际响应媒体类型）。

输出位置：`<批次>/<vendor>/<chat|anthropic|responses|common>/<page_id>.md`，旁边是 `<page_id>.meta.json`。`raw/`保存原始响应，`index.json`列出本槽来源与缺口。最外层 `manifest.json` 是唯一交接入口，`source-review.md` 是可读来源报告。

例如华为chat下面有 v2-reference.md 与 openai-reference.md；DeepSeek responses下面有 api.md 与 compatibility.md。二者的区别分别用 variant 和 role/relationship 表示，不能通过文件数推断为多种协议。

## Manifest

- schema_version: 新批次为 `2.0`；校验器继续读取历史 `1.0`。新增common文档类型，第二个skill必须识别后再消费。
- run_id / started_at / completed_at：真实批次和UTC时间；展示日期按用户时区。
- normalizer_version：提取器及归一化逻辑版本。
- registry：本轮使用的全部输入清单、范围及待核验项。
- documents：每个source的一条记录。该记录同时保存为meta.json。
- previous_manifest：可选上一轮入口；空值表示首次。
- removed_source_ids：仅表示清单移除，不能推断官网已删除。

Document沿用source字段，另有 checked_at、fetch_status、comparison_ready、attempts、body_path、raw_path、body_sha256、raw_sha256、body_chars、final_url、canonical_url、extraction_method、response_headers、body_links、change_status。

- `fetch_status=fetched`：抓到正文且通过基础检测；`failed`：失败或正文检测未通过。
- `review_status=content_review_required|verified|partial|unresolved`：人工审核状态。默认待审；verified需记录review_note和reviewed_at。
- `comparison_ready=true`：已验证正文可以供比较；仍不代表整个平台文档覆盖完整。candidate角色即使可读也不应直接用作唯一依据。
- `change_status=baseline|unchanged|content_changed|unknown_fetch_failed|unknown_normalizer_changed|source_changed_review_required`：仅正文级检测，不是字段语义差异。
- attempts保留每次实际URL、HTTP状态、错误及原始响应哈希；无响应不可伪造HTTP状态。
- locale/scope不可丢弃。跨语言/地区来源不能默默合并；模型或套餐细节存在正文中，由skill2抽取。
- raw是实际取得的HTML/Markdown/工具正文，不可把工具提取文本称为原始HTML。导入时另外记录 import_method、imported_from_url、imported_at、is_full_capture。
- 所有path相对于本轮manifest目录，不使用机器专属路径。source_id不得随标题/URL变化而变化；迁移时保留历史关联。

## 完整性与例外

index.json覆盖24个厂商协议槽位。coverage_status区分 incomplete、core_pages_captured_review_pending、reviewed_core_scope。后者只在对应来源被验证且已记录未覆盖边界时使用，不声称“全网完整”。

gaps至少包含 vendor、protocol、status、reason、checked_urls、as_of；status为 not_found、partial、ambiguous或fetch_failed。记录缺失的请求/响应/流式/错误/兼容性内容及下一步办法。正文冲突保留双方，不在采集层裁决产品实际行为。

## 第二个skill的责任

验证schema版本和路径/哈希，再读取正文。使用厂商、协议、variant、scope及role构建字段记录。不把某一模型限制泛化。不将空槽/失败视为不支持。针对未verified来源提示证据不足，不静默跳过。语义diff、字段归一化和三份“厂商为列、字段为行”的横向对比报告属于skill2，本skill不生成这些结论。

## 历史

每次采集创建新批次。正式交付后的批次不可改写。审核/失败恢复可在本轮交付前完成，保留attempts。无上一轮快照时只能建立基线。跨normalizer版本需重处理前后原始文件至同版本后再比较。

## 机器校验

使用同目录 `manifest.schema.json` 校验交接字段；再运行 `python3 <skill目录>/scripts/validate_baseline.py <manifest.json>` 验证24个槽位、路径、哈希及元数据一致性。通过仅代表文件完整性，不代表网页全部字段已抓齐。

`freshness` 区分 live_http、live_browser、official_export、cached_unknown；缓存时效未知不得标 comparison_ready。`last_success` 保留最近一次成功采集哈希/时间及批次，在一轮失败之后仍可追溯；`previous_check_failed=true` 时变化相对于最近成功基线，不可说相对于昨天。

历史引用：previous_manifest 相对本批次根目录；last_success.origin_manifest 相对持有它的当前manifest目录，last_success.body_path相对该origin_manifest所在目录。失败后的差异基准须沿这个引用回溯，不能把旧body_path直接放在失败批次下读取。

## 公开版规则

仓库入口默认 public_capture=true，normalizer_version带-public后缀。正文中的邮箱、签名/认证URL查询值与私有资源URL会脱敏。公开批次的raw_path为null，raw_sha256保留原始响应的哈希；raw_retention=omitted_from_public_snapshot。公开版不保存原始HTML、网页脚本或阅读服务转储，因此无法仅靠公开文件重跑原始提取。私有本地可用--include-raw保存原始响应，发布脚本拒绝这种批次。不要将公开正文哈希和未脱敏正文直接比较。

## 公共来源与排除项（v2）

- `protocol=common` 表示存储在与三个协议同级的common目录，不是第四种API协议。必须配置非空、无重复的 `applies_to`，值仅限chat/anthropic/responses。
- 原有source_id永久保留。例如 `deepseek.chat.thinking_mode` 迁至common后仍使用原ID；按protocol和applies_to判定归属，不解析ID字符串。只移动目录不应报告官网内容变化。
- 每个协议index.json的 `sources` 是该协议全部输入，包括直接来源和适用的公共来源；`direct_sources`、`shared_sources` 分别列出两类ID。common/index.json列出唯一保存的公共来源及适用协议。通过manifest.documents解析ID到body_path。
- 公共文档每轮只抓一次，不复制进各协议目录。其失败使依赖它的协议覆盖状态为incomplete；其变化在changes.json中携带 `affected_protocols`，第二个skill重新检查这些协议的相关部分。不能把公共文档里某个协议的限制套用到全部协议。
- `registry.excluded_sources` 保留不参与常规采集的完整来源及 `exclusion_reason`。它们不生成正文、meta或每日变化记录。DeepSeek json_mode和kv_cache本轮按用户确认退出常规采集；历史快照保留。
- 每个厂商README.md列出正文位置、用途、适用协议和官方URL；无需靠文件数量猜测协议范围。
- DeepSeek现为7份活动MD：chat/api；anthropic/api、compatibility；responses/api、compatibility；common/thinking-mode、tool-calls。
