---
article_id: 42a1e70dc061947b5abd
source_content_hash: 561070237cc5e866f287003f73e85306528cde469b185b502ea364df128fee90
generated_at: '2026-12-18T01:53:45+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 561070237cc5e866f287
source_anchor: a background job that runs for up to 24 hours while your agent keeps
  working and replying
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-18T01:53:44+00:00'
  source_content_hash: 561070237cc5e866f287003f73e85306528cde469b185b502ea364df128fee90
  reading_scope: full_text
---

# Claude Managed Agents 测试支持 MCP Tasks

博客当时介绍，MCP 服务器可将调用作为 MCP Task 后台运行，最长 24 小时，同时代理继续工作并回复消息，任务结束后结果返回代理。创建会话时须将 async_tools 设为启用。该测试功能面向 Claude API、AWS 上的 Claude Platform 和 Google Cloud 上由 Anthropic 管理的 Claude Models 的合资格模型。

**阅读价值：**开发者可把耗时工具调用转为后台任务，在保持会话响应的同时接收完成结果。

**证据与限制：**MCP 服务器须支持 MCP Tasks 扩展及 2026-07-28 协议版本；任务运行期间持续计入会话运行时长费用，且仅适用于合资格模型。

[原文](https://claude.com/changelog/mcp-tasks-on-claude-managed-agents)
