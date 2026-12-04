# 采集输出契约 v3

未指定 `--output` 时，在命令当前目录下按东八区（UTC+08:00）创建 `YYYYMMDDHHmm/`，例如 `202612040935/`。时间取启动时刻，精确到分钟；目录已存在则报错，不覆盖。显式指定的相对路径仍相对于命令当前目录解析。manifest 内的时间戳保持带时区的 UTC ISO 8601 格式。

输出根目录：`manifest.json`（总结果）、`report.md`（同一结果的人类可读版）及厂商目录。
每个厂商有chat、anthropic、responses；有共享资料时加common。目录内仅正文MD，无单篇meta、协议index、原始网页或独立schema文件。硅基同页请求Schema可作为正文内的JSON代码块保留，用于保存嵌套字段及约束。

manifest含schema_version、collector_version、started_at、completed_at、counts、documents、gaps。
每条documents对应sources.json同一source_id：vendor、protocol、url、path、status(success/failed)、checked_at、error、warning、applies_to。成功另有final_url、method、sha256。public_capture标记公开输出供仓库发布检查使用。
path相对manifest目录；失败时是计划路径，文件不存在。common通过applies_to关联协议，不重复正文。gaps记录没有合适采集入口的协议，包括因材料不符合范围而明确排除的情况；保留空目录并注明原因，不下载不符合范围的替代材料。

sources.json唯一决定采集URL与输出位置。manifest不复制配置，只记录结果，不是采集配置。
成功只表示本次下载和基础检查通过。warning是来源清单中注明的已知材料限制，不是每次自动逐字段审核的结果；不为空时仍需处理，不推断完整。硅基内嵌数据无法解析时记为failed及error，不退回不完整静态正文。未找到入口不等于不支持。

下一阶段以source_id对应不同批次，以sha256检测正文变化，但先检查collector_version与method，避免转换逻辑变化误报官网更新。第一阶段不执行差异或兼容性判断。
