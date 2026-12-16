---
article_id: d6e451f57e7caa4321f3
source_content_hash: 1ffbaa493b1bf4833a4f46945b48ccf76abe505fbb881e8673987daa9840f809
generated_at: '2026-12-16T03:44:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 1ffbaa493b1bf4833a4f
source_anchor: Claude Code can now subscribe to events from Model Context Protocol
  (MCP) servers that offer them.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T03:44:39+00:00'
  source_content_hash: 1ffbaa493b1bf4833a4f46945b48ccf76abe505fbb881e8673987daa9840f809
  reading_scope: full_text
---

# Claude Code 推出 MCP 事件订阅测试版

博客介绍，Claude Code 当时可订阅支持事件功能的 Model Context Protocol（MCP）服务器，并在构建完成等事件到达后采取行动。该功能为 Pro、Max 和 Ultra 方案的主动开启测试版，须在本地终端用 v2.1.345 或更高版本，并设置 CLAUDE_CODE_EXPERIMENTAL_MCP_EVENTS=1。

**阅读价值：**可用于试验由构建完成等外部事件触发 Claude 后续操作的本地工作流，并按文中版本、方案和环境变量要求完成启用。

**证据与限制：**仅适用于主动提供事件的 MCP 服务器，且当时限于指定付费方案和本地终端。测试版可能根据反馈变化，博客未报告稳定性、兼容范围或效果评测。

[原文](https://claude.com/changelog/mcp-event-subscriptions-in-claude-code)
