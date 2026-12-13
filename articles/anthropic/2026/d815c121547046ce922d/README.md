# CodeRabbit 如何用 Claude 构建编码代理编排系统

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-27

AI 代码审查平台 CodeRabbit 在 Claude 基础上构建了一个代理编排层，在生成代码之前先运行结构化规划阶段：协调 Opus、Sonnet、Haiku 多个模型分析需求、显式化隐含假设，产出可由团队评审的产品需求文档（PRD），再交给 Claude Code 生成实现计划。其动机是观察到的常见失败模式：代码能编译通过测试但不符合团队真实意图。团队还搭建了包含 LLM 评委的计划质量评测体系，通过对比有无规划步骤的产出来衡量规划价值。

### 用途

为使用 AI 编码工具的团队提供了先规划后生成代码的工作流程参考：如何显式化隐含需求、按任务复杂度分配不同模型层级、以及如何为规划质量自建评测框架。附带的最佳实践清单可直接用于改进 AI 编码提示和规划。

### 证据与限制

这是官方系列文章中 CodeRabbit 的自述经验，基于其内部评测和开发流程，未提供严格的对照实验数据或量化改进指标；所述产品功能和效果为博客介绍时的状态，不保证与当前产品一致。

[原文](https://claude.com/resources/articles/how-coderabbit-used-claude-to-build-an-agent-orchestration-system)
