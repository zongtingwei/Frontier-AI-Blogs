---
article_id: d308875118d709352919
source_content_hash: fa0c75cfc6b9cc6bd3e7f730d2639649e12a75c0f615bdd8ee2fab90aec54c04
generated_at: '2026-11-13T06:52:43+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 87aae688fa5805
source_anchor: Build commands, directory layout, monorepo structure, coding conventions,
  and team norms all fit naturally here.
validation: schema, Chinese text, exact source anchor, source version
---

# 引导 Claude Code：如何选择 CLAUDE.md、技能、钩子与子代理

文章比较 Claude Code 的七种行为定制机制，按加载时机、上下文成本、压缩后保留方式和指令权重说明适用场景。其建议是用 CLAUDE.md 保存项目常识、路径规则承载局部约束、技能组织可复用流程、子代理隔离支线任务、钩子触发自动化，并区分输出样式与追加系统提示；对必须严格阻止的行为，强调通过钩子、权限和托管设置实施约束。

**阅读价值：**可作为整理团队代理配置的决策参考，帮助减少无关指令长期占用上下文，并区分模型遵循的文字要求与执行层面的强制控制。

**证据与限制：**这是当时的配置指南，不是各机制效果的对照评测；文中钩子虽按事件确定触发，但 prompt 和 agent 类型的输出仍依赖模型判断，不能把所有钩子都视为确定性执行。

[原文](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more)
