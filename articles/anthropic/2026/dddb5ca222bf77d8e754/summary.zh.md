---
article_id: dddb5ca222bf77d8e754
source_content_hash: 34c7c792bf0387d7fdb5152697b83e8e2c53121036ff2d257d5d0dc0f5731397
generated_at: '2026-12-04T12:16:32+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 34c7c792bf0387d7fdb5
source_anchor: add a tool, change its schema, or move a server tool
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:32+00:00'
  source_content_hash: 34c7c792bf0387d7fdb5152697b83e8e2c53121036ff2d257d5d0dc0f5731397
  reading_scope: full_text
---

# 会话中修改工具定义并保留缓存

博客介绍，当时可在对话中途添加工具、修改其 schema，或将服务器工具升级到新版本，而不使提示词缓存失效。会话中途 system message 里的 `tool_addition` 块可携带完整工具定义，让长时间运行的代理继续利用已有缓存节省成本。

**阅读价值：**适合需要在持续会话中调整工具能力、同时避免丢失既有提示词缓存收益的代理应用。

**证据与限制：**该功能当时在 Claude API 处于 beta，需使用 `inline-tools-2026-09-15` 请求头；同时使用 MCP 连接器的 `mcp-client-2026-09-15` 请求头时，定义可以是 MCP 工具集。

[原文](https://claude.com/changelog/tools-in-mid-conversation-system-messages)
