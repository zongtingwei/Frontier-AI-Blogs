# 收录来源与规则

核查日期：2026 年 11 月 13 日。来源配置见 [sources.yaml](../config/sources.yaml)。

## 来源

| 公司 | 站点或栏目 | 博客入口 |
|---|---|---|
| OpenAI | OpenAI | 站点地图、News RSS、News 列表 |
| OpenAI | OpenAI Developers | 站点地图、Blog 列表 |
| Anthropic | Anthropic | 站点地图、News、Research、Engineering、Institute 列表 |
| Anthropic | Claude | 站点地图、resources/articles 列表 |
| Anthropic | Claude Developers | 站点地图、claude.dev 首页博客列表 |
| Anthropic | Alignment Science | 首页历史博客列表 |
| Anthropic | Transformer Circuits | 首页历史列表、Atom feed.xml |

## 收录范围

收录英文或默认语言的官方博客，包括新闻、研究、工程、产品发布、应用指南和客户案例。翻译镜像、视频和普通产品页不单独收录。

## 链接与日期

- `claude.com/blog` 已迁移至 `claude.com/resources/articles`；旧链接按页面的规范链接合并。
- OpenAI 的客户案例、工作指南、Academy 和嵌套 `/index/` 路径均纳入收录。
- Anthropic 的 `/news/product` 等分类页用于发现博客，不作为博客归档。
- Transformer Circuits 的 Atom `updated` 字段保存为更新时间。
- 发布日期取官方 RSS 或正文元数据、标题附近的日期。页面底部相关阅读的日期不作为当前博客的发布日期。
- 研究摘要页和论文链接页分别标记为 `short_page`、`reference_page`，并保留论文链接。

## 维护记录

来源检查结果保存在 `state/sources.json`，待重试条目保存在 `state/pending.jsonl`。正文获取成功后才计入归档数量。

## 技术报告与模型卡

报告入口：OpenAI Deployment Safety Hub（含完整列表数据和站点地图）、Anthropic System Cards，以及官方博客引用的 PDF 和研究论文。历史报告的发现记录、收录判断与复核结果保存在 `state/report-inventory.json`。

收录官方技术研究报告、System Card、Model Card 及补充修订。第三方引用、政策与经济报告、产品手册、定价表和单独图表不作为技术报告收录。官方 PDF 以原始字节保存并计算 SHA-256，PDF 使用 Git LFS。相同文件的镜像链接合并；同一地址更新文件时保留历史版本。只有月份的发布日期保留月份，不补造具体日期。

报告全文提取后，分别生成中文摘要、核对原文、翻译英文并审校，再进行三大主题分类与复核。需要缩小处理范围时，仅使用报告概述或已核对的高层摘要，并记录依据范围；不把概述审阅标为全文审阅。中英文报告目录按公司与报告类型分别生成。每日发现新增报告，近期报告每天检查更新，其余文件每周复查。发现入口异常、文件下载失败或摘要未完成会保留重试状态，不显示在阅读目录里。

报告专题按主要研究或应用目的判断。通用模型卡中的生物风险、医疗知识与健康回复安全评测归入大模型能力或安全，不因此添加生命科学标签。专门的生物医药模型、医疗评测、蛋白设计、基因组及临床研究仍归入生命科学。
