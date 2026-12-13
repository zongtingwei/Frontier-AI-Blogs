---
article_id: 2b654ab1722c364faca8
source_content_hash: dc634fc4cfa06e9ac025ef02095499253a7bc9af2d3b7ebf4e4b981aa24dfac4
generated_at: '2026-12-13T12:36:04+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: dc634fc4cfa06e9ac025
source_anchor: The subagent does the doc-searching in its own context, follows detailed
  instructions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:03+00:00'
  source_content_hash: dc634fc4cfa06e9ac025ef02095499253a7bc9af2d3b7ebf4e4b981aa24dfac4
  reading_scope: full_text
---

# Claude Code 工具设计方法：从模型视角出发

Anthropic 的 Claude Code 团队以模型自身能力为出发点设计代理工具，通过 AskUserQuestion、TodoWrite 到 Task、Grep 与 Agent Skills 等案例说明工具的添加、替换与移除逻辑。博客指出随着模型（如 Opus 4.5）能力增强，早期帮助模型的工具可能转为限制，需持续重新评估；并介绍了渐进式披露和用 Claude Code Guide 子代理在独立上下文中检索文档、保持主代理上下文整洁的做法。

**阅读价值：**为构建代理的开发者提供具体的工具设计决策经验：何时应提供单个通用工具而非多个专用工具、如何通过阅读模型输出迭代工具、如何用渐进式披露在不增加工具的情况下扩展能力，并警示需随模型升级重新审视旧工具假设。

**证据与限制：**内容为 Anthropic 团队基于 Claude Code 开发过程的经验总结，工具效果（如 Claude 倾向于调用该工具、输出质量良好）为团队自报观察，无独立评测数据；作者也承认 Claude Code Guide 方案仍有不足，如询问配置问题时 Claude 仍可能混淆。

[原文](https://claude.dev/blog/seeing-like-an-agent)
