# AI 智能体的常见工作流模式及适用场景

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-05

文章梳理顺序、并行和评估器—优化器三类智能体工作流：分别用于存在先后依赖的任务、可独立执行的子任务，以及需要依据明确标准反复改进的输出。作者建议先测试单智能体，只有发现可靠性、延迟或质量瓶颈后再增加编排复杂度。并行任务应预先设计结果汇总方式，迭代工作流则需设置质量阈值、最大轮数及失败处理机制。

### 用途

提供可直接用于架构讨论的选择标准，帮助团队根据任务依赖、成本、延迟和可测量质量收益选择工作流。

### 证据与限制

这是基于团队实践的设计指南，未提供统一对照实验或量化收益；并行与多轮评估的价值取决于任务独立性、汇总策略和评价标准。

[原文](https://claude.com/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them)
