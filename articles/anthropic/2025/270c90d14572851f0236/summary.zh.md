---
article_id: 270c90d14572851f0236
source_content_hash: 7034408e68f56a558bfff0e2a0c4aeda2f070f1fd87955826afbc4da8e3d38a3
generated_at: '2026-12-13T12:37:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7034408e68f56a558bff
source_anchor: a native VS Code extension, version 2.0 of our terminal interface,
  and checkpoints
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:16+00:00'
  source_content_hash: 7034408e68f56a558bfff0e2a0c4aeda2f070f1fd87955826afbc4da8e3d38a3
  reading_scope: full_text
---

# Claude Code 更新：原生 VS Code 扩展、终端界面 2.0 与检查点功能

博客介绍 Claude Code 的多项升级：原生 VS Code 扩展（beta）可在侧边栏实时显示内联 diff；终端界面更新至 2.0，改进状态可见性并支持 Ctrl+r 搜索历史提示词。新推出的检查点功能在每次代码修改前自动保存状态，按两次 Esc 或用 /rewind 可回滚代码或对话；默认模型切换为 Claude Sonnet 4.5。Claude Agent SDK（原 Claude Code SDK）开放 Claude Code 的核心工具、上下文管理与权限框架，并支持 subagents 和 hooks。

**阅读价值：**开发者可了解各更新的获取方式与适用场景：IDE 用户装 VS Code 扩展，终端用户更新本地安装获得检查点，团队可用 Agent SDK 构建定制 agent（如合规、网络安全、代码调试）。检查点仅覆盖 Claude 的编辑，需配合版本控制使用。

**证据与限制：**基于 Anthropic 官方产品发布公告，描述当时的功能状态；VS Code 扩展为 beta 版，功能可用性以官方文档为准。

[原文](https://www.anthropic.com/news/enabling-claude-code-to-work-more-autonomously)
