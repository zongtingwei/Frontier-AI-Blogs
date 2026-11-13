# 让 Claude Code 更自主地完成工作

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-29

文章介绍 Claude Code 当时的升级，包括原生 VS Code 扩展测试版、终端界面 2.0 和检查点，并以 Sonnet 4.5 支持更长、更复杂的开发任务。检查点在 Claude 修改前保存代码状态，允许恢复代码、对话或两者；子智能体、hooks 和后台任务则分别支持并行工作、自动触发检查及维持长时间进程。文中也介绍 Claude Agent SDK 对核心工具、上下文管理和权限框架的开放。

### 用途

为开发者选择 IDE 或终端工作方式，以及安排自动检查、后台服务和可恢复的探索性修改提供功能参考。

### 证据与限制

检查点只覆盖 Claude 的编辑，不覆盖用户编辑或 Bash 命令，因此原文建议结合版本控制使用；文章未提供长任务成功率或恢复完整性的量化评测。

[原文](https://www.anthropic.com/news/enabling-claude-code-to-work-more-autonomously)
