---
article_id: 2b654ab1722c364faca8
source_content_hash: b16430830e15f1f93ca7791fcc1663bc8e62e76c020f103d9c5474a82a552817
generated_at: '2026-11-13T07:01:54+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b99b6095cb1a4f
source_anchor: You want to give it tools that are shaped to its own abilities.
validation: schema, Chinese text, exact source anchor, source version
---

# 像智能体一样看问题：Claude Code 的工具设计

文章回顾 Claude Code 团队如何根据模型能力调整工具：提问功能经历计划参数和 Markdown 格式尝试后，改为独立的 AskUserQuestion；待办列表则逐步被支持依赖和跨智能体更新的 Task 工具替代。团队还从预先检索代码片段转向让模型主动搜索，并通过 Skills 的渐进式披露及专门查阅文档的子智能体控制上下文负担，强调持续观察输出、验证旧假设。

**阅读价值：**为智能体开发者判断何时新增工具、调整接口或隔离检索上下文提供具体设计案例。

**证据与限制：**结论来自 Claude Code 团队的迭代经验，缺少统一量化对照；工具是否有效取决于模型能力、任务目标和运行环境。

[原文](https://claude.dev/blog/seeing-like-an-agent)
