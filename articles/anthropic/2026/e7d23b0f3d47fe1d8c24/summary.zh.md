---
article_id: e7d23b0f3d47fe1d8c24
source_content_hash: 18479ae576f979dd5861065eb73d4c55202f96800113a6d0d080146232d65d0d
generated_at: '2026-11-13T07:01:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 8c69871e6dd9f0
source_anchor: Subagents are self-contained agents that operate with their own context
  windows.
validation: schema, Chinese text, exact source anchor, source version
---

# 何时以及如何在 Claude Code 中使用子智能体

文章介绍 Claude Code 子智能体如何通过独立上下文执行代码探索、修改或审查，并仅向主会话返回相关结果，适用于大量资料阅读、彼此独立的任务和需要新视角的验证。文中梳理自然语言调用、自定义子智能体、CLAUDE.md、技能和钩子的不同用途，建议先明确任务范围与交付格式，再逐步自动化重复流程，同时衡量启动开销、依赖关系及并行编辑冲突。

**阅读价值：**可用于判断代码任务是否值得委派，并为团队设计研究、实现、审查之间的交接方式及权限配置。

**证据与限制：**属于使用指南，未提供受控效率评测；小任务、强依赖流程及同文件修改未必受益，文中子智能体也不能彼此直接通信。

[原文](https://claude.com/resources/articles/subagents-in-claude-code)
