---
article_id: 7d8133c610b515e009a4
source_content_hash: 9773e37fea8da1728cdfdb1f75c9c98d707621643a01fe28a247512b1bef36d3
generated_at: '2026-11-13T07:01:55+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b99b6095cb1a4f
source_anchor: The advisor never calls tools or produces user-facing output, and only
  provides guidance to the executor.
validation: schema, Chinese text, exact source anchor, source version
---

# 顾问策略：按需提升智能体的推理能力

文章介绍当时以测试版推出的 advisor 工具：由 Sonnet 或 Haiku 全程执行任务，遇到难题时咨询 Opus，后者只返回建议、不调用工具或直接面向用户输出。官方评测中，Sonnet 搭配顾问在 SWE-bench Multilingual 上提高 2.7 个百分点，单任务成本降低 11.9%；Haiku 在 BrowseComp 上从 19.7% 升至 41.2%，并可设置调用上限、分别追踪两类模型的用量。

**阅读价值：**提供按需调用高能力模型的成本优化方案，适合用现有评测集比较单模型与顾问组合的质量和费用。

**证据与限制：**这些是特定模型、基准及工具配置下的官方评测；部分对照的 thinking 和系统提示设置不同，不能将收益仅归因于顾问机制，也不能保证实际任务同幅改善。

[原文](https://claude.com/resources/articles/the-advisor-strategy)
