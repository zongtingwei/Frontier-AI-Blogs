# 当 AI 构建自身：Anthropic 关于递归自我改进的证据分析

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

Anthropic Institute 发布的分析文章，梳理 AI 加速 AI 开发的内外部证据。外部基准方面，METR 测得的模型可独立完成任务时长约每四个月翻倍，SWE-bench 与 CORE-Bench 均在两年内被饱和。内部数据方面，截至2026年5月，合并进 Anthropic 代码库的代码超过80%由 Claude 编写，2026年第二季度工程师人均每日合并代码量为2024年的8倍；在固定目标的模型训练提速测试中，Claude 从约3倍加速（Opus 4，2025年5月）提升到约52倍（Mythos Preview，2026年4月）。文章指出人类目前仍主导问题选择与研究判断，并提出三种可能情景，包括完整的递归自我改进，以及需要全球可验证协调机制才能实现的放缓或暂停。

### 用途

了解 Anthropic 自报的 AI 辅助研发效率数据、公开基准趋势及其对递归自我改进风险的评估，可作为讨论 AI 研发自动化、治理与暂停协调机制的参考资料。

### 证据与限制

8倍代码量为行数统计，作者承认可能高估真实效率；4倍产出为员工主观估计且可能偏高；训练提速测试的绝对倍数取决于起始代码改进空间，不代表真实训练加速；自动化研究 Agent 的结果未完全迁移到生产规模模型；所有数据来自 Anthropic 自报，研发判断的评估存在度量与判官偏差。

[原文](https://www.anthropic.com/institute/recursive-self-improvement)
