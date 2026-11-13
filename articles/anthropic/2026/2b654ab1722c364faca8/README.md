# 像智能体一样看问题：Claude Code 的工具设计

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-10

文章回顾 Claude Code 团队如何根据模型能力调整工具：提问功能经历计划参数和 Markdown 格式尝试后，改为独立的 AskUserQuestion；待办列表则逐步被支持依赖和跨智能体更新的 Task 工具替代。团队还从预先检索代码片段转向让模型主动搜索，并通过 Skills 的渐进式披露及专门查阅文档的子智能体控制上下文负担，强调持续观察输出、验证旧假设。

### 用途

为智能体开发者判断何时新增工具、调整接口或隔离检索上下文提供具体设计案例。

### 证据与限制

结论来自 Claude Code 团队的迭代经验，缺少统一量化对照；工具是否有效取决于模型能力、任务目标和运行环境。

[原文](https://claude.dev/blog/seeing-like-an-agent)
