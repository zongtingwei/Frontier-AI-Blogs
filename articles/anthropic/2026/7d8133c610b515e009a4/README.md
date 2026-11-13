# 顾问策略：按需提升智能体的推理能力

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-09

文章介绍当时以测试版推出的 advisor 工具：由 Sonnet 或 Haiku 全程执行任务，遇到难题时咨询 Opus，后者只返回建议、不调用工具或直接面向用户输出。官方评测中，Sonnet 搭配顾问在 SWE-bench Multilingual 上提高 2.7 个百分点，单任务成本降低 11.9%；Haiku 在 BrowseComp 上从 19.7% 升至 41.2%，并可设置调用上限、分别追踪两类模型的用量。

### 用途

提供按需调用高能力模型的成本优化方案，适合用现有评测集比较单模型与顾问组合的质量和费用。

### 证据与限制

这些是特定模型、基准及工具配置下的官方评测；部分对照的 thinking 和系统提示设置不同，不能将收益仅归因于顾问机制，也不能保证实际任务同幅改善。

[原文](https://claude.com/resources/articles/the-advisor-strategy)
