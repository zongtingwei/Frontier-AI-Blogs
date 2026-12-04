# Claude Sonnet 5 发布及 Sonnet 4.6 迁移注意事项

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-30

官方报告称，Claude Sonnet 5 在推理、工具使用、编码和知识工作方面较 Sonnet 4.6 有显著提升，性能接近 Opus 4.8 且价格更低；截至 8 月 31 日的 introductory pricing 为每百万输入 token 2 美元、输出 token 10 美元。它在所有计划提供，并作为 Free 和 Pro 默认模型。迁移要点包括 1M token 上下文、128K 最大输出、默认启用 adaptive thinking；budget_tokens 手动扩展思考及非默认 temperature、top_p、top_k 会返回 400，新分词器使同一文本约多产生 30% token。

### 用途

可用于比较模型选型、核算限时 API 价格，并在从 Sonnet 4.6 迁移前调整采样参数、思考预算及 token 用量预估。

### 证据与限制

性能和 agentic 能力均为官方表述，博客未列评测数据或独立验证；所列价格为截至 8 月 31 日的介绍价，不能视为长期价格。

[原文](https://claude.com/changelog/claude-sonnet-5)
