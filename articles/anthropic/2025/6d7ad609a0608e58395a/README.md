# Effective context engineering for AI agents：智能体上下文工程方法

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-29

Anthropic 介绍上下文工程作为提示工程的演进：核心是用最少的高信号 token 集合最大化模型达成目标行为的可能性，原因是所有模型都存在 context rot（上下文 token 增多时召回能力下降）。博客给出系统提示、工具设计、few-shot 示例的编写原则，讨论即时检索的智能体搜索范式，并针对长时任务提出压缩（compaction）、结构化笔记（agentic memory）和子智能体架构三种技术，均以 Claude Code、Claude 玩 Pokémon 等产品实践为例。

### 用途

为构建多轮、长时程智能体提供可直接套用的实践指南：如何划分提示结构、设计低冗余工具集、选择检索策略，以及在上下文溢出时选择压缩、笔记或多智能体方案；文中调优压缩提示时先最大化召回再提精度的建议可直接用于工程实现。

### 证据与限制

内容为 Anthropic 基于其产品（Claude Code 等）与客户协作的工程经验总结，非系统对照实验；context rot 等结论引用第三方基准研究；具体效果随模型能力变化，博客自述这些技术将持续演进。

[原文](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
