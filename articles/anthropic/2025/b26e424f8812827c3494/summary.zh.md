---
article_id: b26e424f8812827c3494
source_content_hash: 99122f67e33126603b25c39cd00473791cebf2d36ae835df7acb9990d2f1fa7b
generated_at: '2026-12-13T12:36:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 99122f67e33126603b25
source_anchor: A hook is a custom shell command that you create to execute automatically
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:37+00:00'
  source_content_hash: 99122f67e33126603b25c39cd00473791cebf2d36ae835df7acb9990d2f1fa7b
  reading_scope: full_text
---

# Claude Code hooks 配置指南：八种钩子事件与调试方法

博客介绍 Claude Code hooks 的配置方法：钩子是在特定事件发生时自动执行的自定义 shell 命令，可在操作前后拦截、注入上下文或自动审批。文章逐一说明八种钩子事件（PreToolUse、PermissionRequest、PostToolUse、PreCompact、SessionStart、Stop、SubagentStop、UserPromptSubmit）的触发时机与常见用途，并给出 JSON 配置示例、matcher 语法、stdin 输入与退出码/结构化 JSON 输出机制、三层设置文件位置、60 秒默认超时及安全注意事项。

**阅读价值：**可作为配置 Claude Code 钩子的操作参考：按场景选择钩子类型（如 PostToolUse 自动运行 Prettier、PermissionRequest 自动批准测试命令、SessionStart 注入 git 状态），并学习用 transcript 文件和日志包装脚本调试钩子。

**证据与限制：**内容针对已熟悉 Claude Code 基础的开发者，属于产品文档性介绍，不含实测数据；钩子以用户权限执行任意 shell 命令，配置需自行注意输入校验与安全风险。

[原文](https://claude.com/resources/articles/how-to-configure-hooks)
