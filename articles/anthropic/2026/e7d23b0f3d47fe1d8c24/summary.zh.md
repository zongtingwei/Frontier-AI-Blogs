---
article_id: e7d23b0f3d47fe1d8c24
source_content_hash: 3d8390a649a6c9fb2fca88863262ce1e0871dfb6aaf20bd705660270c5383782
generated_at: '2026-12-13T12:35:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3d8390a649a6c9fb2fca
source_anchor: a subagent is an isolated Claude instance with its own context window
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:45+00:00'
  source_content_hash: 3d8390a649a6c9fb2fca88863262ce1e0871dfb6aaf20bd705660270c5383782
  reading_scope: full_text
---

# Claude Code 子代理的使用时机与方法指南

博客介绍 Claude Code 的 subagent 机制：每个子代理拥有独立上下文窗口，完成任务后只返回结果，可并行运行并可配置不同权限。文章列举适合委派的场景（研究型任务、多个独立任务、需要无偏见的审查、提交前验证、分阶段流水线），并给出四种调用方式：对话式提示、自定义子代理（.claude/agents/）、CLAUDE.md 规则、Skills 与 Hooks 自动化。同时指出不适合使用子代理的情形，如顺序依赖任务、同一文件的编辑和小任务。

**阅读价值：**帮助开发者在 Claude Code 中判断何时委派子代理、如何写出有效提示（明确范围、显式要求并行、指定输出格式），以及如何通过自定义子代理和 CLAUDE.md 把重复流程固化为团队共享配置；文中的经验规则（如需读十个以上文件或三个以上独立任务时考虑委派）可直接用于日常编码工作流。

**证据与限制：**内容基于博客发布时的 Claude Code 功能描述，具体命令（如 /agents、/tasks、Ctrl+B）和配置路径可能随版本更新变化；文中关于效率提升的表述为官方经验性建议，未附量化基准；需参阅官方文档确认当前行为。

[原文](https://claude.com/resources/articles/subagents-in-claude-code)
