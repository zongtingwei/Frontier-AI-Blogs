# CodeRabbit 如何用 Claude 构建编码前的智能体规划系统

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-27

文章介绍 CodeRabbit 在代码生成前加入多模型规划层，先梳理需求、约束和隐含假设，形成经团队审阅的产品需求文档，再交给 Claude Code 细化实施计划。Opus 负责高层编排，Sonnet 组织规划步骤，Haiku 承担上下文提炼等窄任务。团队还建立计划质量评估，比较有无规划时的代码功能、额外范围和 token 消耗，以调整计划粒度。

### 用途

为减少“测试通过却偏离需求”的返工提供方法：提前暴露假设、保留决策文档，并把规划质量与下游代码结果联合评估。

### 证据与限制

文章提供架构和实践经验，但未公布对照实验规模或量化收益；模型分工与计划粒度需依任务评估，不能保证规划可消除需求遗漏。

[原文](https://claude.com/resources/articles/how-coderabbit-used-claude-to-build-an-agent-orchestration-system)
