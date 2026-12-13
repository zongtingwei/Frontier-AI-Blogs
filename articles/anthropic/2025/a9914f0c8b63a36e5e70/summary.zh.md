---
article_id: a9914f0c8b63a36e5e70
source_content_hash: ea9529309c077dcc26297e2efeef08b6719c66898387801e2749576e5ac3dd2e
generated_at: '2026-12-13T12:37:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ea9529309c077dcc2629
source_anchor: Nothing in this list is set in stone nor universally applicable
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:40+00:00'
  source_content_hash: ea9529309c077dcc26297e2efeef08b6719c66898387801e2749576e5ac3dd2e
  reading_scope: full_text
---

# Claude Code 智能体编程最佳实践

博客介绍命令行智能体编程工具 Claude Code 的使用模式：通过 CLAUDE.md 文件定制上下文、配置工具白名单、自定义斜杠命令和 MCP 扩展；给出探索-计划-编码-提交、测试驱动开发、截图迭代等常见工作流；并介绍 headless 模式自动化 CI 任务与多 Claude 并行（git worktree、写码/审查分离）等进阶用法。文中说明这些模式来自 Anthropic 内部团队与外部工程师的实践总结。

**阅读价值：**可作为使用 Claude Code 的操作手册参考：学习如何编写和迭代 CLAUDE.md、管理权限白名单、设计 TDD 与多实例并行工作流，以及在 CI 中用 headless 模式做 issue 分类和代码审查。

**证据与限制：**该博客已停止维护，最新最佳实践以官方文档为准；文中建议为经验性总结，官方明言并非普适规则，效果因代码库、语言和环境而异。

[原文](https://www.anthropic.com/research/claude-code-best-practices)
