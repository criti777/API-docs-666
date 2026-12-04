---
name: collect-model-api-docs
description: 按已确认的官方URL清单采集华为云、火山、DeepSeek、智谱、百炼、百度、天翼云、硅基流动的Chat、Anthropic、Responses API文档，保存Markdown目录并报告失败和缺口。用于下载文档基线、刷新文档材料或维护采集来源；不做跨厂商字段对比。
---

# 采集官方 API 文档

只完成：读取 URL 总表 → 下载正文 → HTML 转 Markdown → 按厂商/协议保存 → 汇报结果。

## 执行

1. 读取 `references/sources.json`，它是唯一采集配置。每条记录包含稳定ID、厂商、协议、文件名、实际下载URL、格式；HTML另有正文选择器，公共文档另有适用协议。
2. 在可写工作目录准备输出路径；默认在执行命令的当前目录下，按东八区（UTC+08:00）运行时间创建 `YYYYMMDDHHmm/`，例如 `202612040935/`；无需传 `--output`，用户指定则使用指定路径。同一分钟重复运行且目录已存在时，指定新路径或下一分钟再运行。脚本拒绝覆盖已有目录，避免混入旧正文。用户明确要求覆盖时，先完成新采集，再替换指定输出；不要把失败文件的旧正文冒充本次下载。
3. 优先在已激活的Python虚拟环境中安装依赖，使用同一个Python解释器执行；若当前环境禁止用户级包，使用环境支持的依赖目录与PYTHONPATH。安装依赖并执行（将 `<skill>` 替换为本技能绝对路径）：

   ```bash
   python -m pip install -r <skill>/scripts/requirements.txt
   python <skill>/scripts/collect.py
   ```

   可选 `--output <输出目录>`、`--registry <自定义清单>`、`--timeout 30`、`--workers 4`。只需Python 3.11+与文档网站网络访问，不需模型API Key、GitHub凭据或浏览器。官方Markdown按正文保存；HTML仅提取配置的正文，保留表格、代码、折叠内容，不用AI摘要代替原文。
4. 阅读输出根目录 `report.md` 和 `manifest.json`。逐条汇报失败URL与错误原因、已知内容缺口及无入口的协议。退出码0表示登记来源均成功，2表示有页面失败但结果已落盘。成功不等于完整性已逐字段审核。
5. 交付整个输出目录。仅有两份总文件，厂商下保留三个协议目录及必要的公共目录；不生成每篇meta.json或每协议index.json。空目录原因写在总报告中，打包时保留空目录。

## 固定范围

- 华为：Chat V2/OpenAI两个版本、Anthropic、Responses共4个官方MD。排除V1。本机无法访问就记录失败，保留正确URL让用户在自己的网络运行；不要因此移除来源或改用缓存。
- 火山12份官方MD；DeepSeek7份（两个公共指南只存common）；智谱7份MD，不额外下载OpenAPI JSON；百炼7份MD。
- 智谱Anthropic：兼容指南不是完整Messages字段规范，明确不采集；目录留空并在gaps中说明，完整字段规范入口尚未确认，不等于不支持。
- 百度：文本Chat1份，Responses7份，Anthropic空；维持已确认的HTML采集，不把含JSON/HTML的`.md`导出误当纯Markdown。排除视觉及重复候选。
- 天翼云：三个协议各1份HTML参考，共用错误说明放common仅1份；不采用图片PDF。
- 硅基：两个HTML参考，Responses空。使用专用提取器解析同一页面内嵌数据，仅还原当前接口的字段、折叠内容、模型/响应页签及示例；请求Schema展开内部引用后附在同一Markdown中，不额外保存JSON。不得执行网页JavaScript、抓取其他页面或保存导航与站点配置。页面结构或引用无法解析时记录失败，不静默退回缺字段的静态正文。官网未写的字段与流式事件规范不自行补齐，成功仍不等于官方规范完整。

## 维护与边界

需要新增或修复来源时，先核对官方页面，再更新唯一清单。已确认URL不因当前运行环境访问受限而移除。不得绕过访问限制；失败继续其他页面。
保留原文中的字段、类型、约束和示例；不自行补全厂商没写的字段。公开输出过滤敏感URL查询值与邮箱，不保留网站脚本或原始HTML。
总记录字段与下一阶段输入见 `references/contract.md`。第二个skill读取manifest定位成功的正文和公共文档；时间差异和跨厂商比较不属于本skill。
