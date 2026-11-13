---
article_id: a9914f0c8b63a36e5e70
source_content_hash: 1e3712ad70dcc6bd458483449446a3e19830322d7b977a367d26bbd956e6e0de
generated_at: '2026-11-13T07:30:31+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a9e15ea3aff9fd
source_anchor: This post outlines general patterns that have proven effective, both
  for Anthropic's internal teams
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Code：智能体编程的最佳实践

文章汇总 Anthropic 内部及外部工程师使用 Claude Code 的经验，涵盖用 CLAUDE.md 提供项目背景、配置工具权限、接入命令行与 MCP，以及通过自定义命令复用流程。核心建议是先探索和规划，再围绕测试或视觉目标迭代实现，并管理上下文、及时纠偏；还介绍了无头自动化、独立审查和工作树并行等工作方式。

**阅读价值：**适合作为构建编程智能体流程的参考清单，重点是明确上下文、提供可验证目标，并将代码生成、检查和修正组织成可重复步骤。

**证据与限制：**页面明确标注已停止维护并迁往官方文档，具体命令、配置与交互方式仅反映历史版本；这些建议并非普遍有效的受控实验结论，跳过权限检查还涉及原文明确指出的风险。

[原文](https://www.anthropic.com/research/claude-code-best-practices)
