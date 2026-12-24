# Claude Opus 5.6 与 Claude Sonnet 5.6 发布：能力提升与安全防护说明

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-21

博客介绍 Anthropic 发布 Opus 5.6 与 Sonnet 5.6 两个模型，定价与前代相同。Opus 5.6 在视觉与空间理解上明显提升，适用于模拟与可视化构建、前端网页工作、读取密集图表和 3D 建模；Sonnet 5.6 在大量重复性工作（如文档审计、幻灯片修改）上更可靠，并成为 claude.ai 免费计划的默认模型。官方报告基准成绩（如 FrontierCode 2.0 Main 上 Opus 5.6 为 57.6%、Sonnet 5.6 为 52.1%）及早期测试者反馈，并说明针对生物学、网络安全、密码学与 LLM 预训练研究的安全分类器会把部分请求重定向到旧模型。

### 用途

可了解两个新模型的定位差异：需要复杂编码、视觉设计、3D 与机器人仿真时选用 Opus 5.6，日常重复性任务用 Sonnet 5.6（API 价格为其一半）；开发者可参考基准表和 effort 设置说明选择性价比档位，并了解四类高风险领域的拦截范围、验证计划申请途径及节假日用量翻倍等活动细节。

### 证据与限制

基准分数为厂商自报，部分内部评测（如计算材料科学基准、CVE Rediscovery）方法未公开；Sonnet 5.6 在 Claude Code 默认设置下成本约高 10%；安全分类器较保守，可能误拦有价值的正常工作；早期测试者反馈与演示（如电路板、虚拟计算机）为模拟或厂商安排的测试，非生产环境验证；RoboDojo Sim 分数来自 Anthropic 自己运行，与外部模型设置可能不同。

[原文](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
