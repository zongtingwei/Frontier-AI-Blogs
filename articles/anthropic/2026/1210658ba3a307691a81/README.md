# 改进 skill-creator：测试、衡量与迭代 Agent Skills

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-03

文章介绍 skill-creator 当时新增的评测编写、基准测试、独立多智能体并行评估和匿名 A/B 比较功能，帮助作者发现质量退化，并记录通过率、耗时与 token 用量。它区分提升模型能力与固化团队流程两类技能，说明如何检验技能是否仍有必要、是否忠实执行流程，并通过调整描述改善触发；官方报告六个公开文档技能中有五个的触发表现得到改善。

### 用途

为技能维护提供具体评估思路：比较启用与未启用技能的结果，跟踪模型升级后的质量和成本，并分别检查输出质量与触发准确性。

### 证据与限制

触发改善来自官方对六个文档技能的测试，正文未提供完整样本、提升幅度或统计分析；通过既定评测不代表覆盖所有真实工作场景。

[原文](https://claude.com/resources/articles/improving-skill-creator-test-measure-and-refine-agent-skills)
