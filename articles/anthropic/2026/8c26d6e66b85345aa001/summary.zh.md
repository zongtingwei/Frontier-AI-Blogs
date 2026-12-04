---
article_id: 8c26d6e66b85345aa001
source_content_hash: 2779b6cda00bbeeec3b8a9ec9a37a96325d99c2823fc1e4bb34bfa02480bba70
generated_at: '2026-12-04T12:16:17+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2779b6cda00bbeeec3b8
source_anchor: With elicitation, a Model Context Protocol (MCP) server can stop partway
  through a call
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:17+00:00'
  source_content_hash: 2779b6cda00bbeeec3b8a9ec9a37a96325d99c2823fc1e4bb34bfa02480bba70
  reading_scope: full_text
---

# MCP elicitation 正式可用

博客介绍，借助 elicitation，Model Context Protocol（MCP）服务器可在调用中途暂停，向用户显示表单或发送链接，再从原处继续，以便用户批准付款、删除数据等步骤。该功能当时在 Pro、Max 和 Ultra 的 Claude 与 Claude Code 正式可用，并正向 Team 和 Enterprise 组织推出，前提是服务器支持。

**阅读价值：**可在 MCP 工具执行敏感操作前加入明确的人为确认，并在完成后延续原调用流程。

**证据与限制：**需要服务器支持 elicitation；Team 和 Enterprise 当时仍处推出阶段。在 Claude Code 终端中，服务器发出请求后会直接显示，答复方式需参阅 elicitation request 文档。

[原文](https://claude.com/changelog/mcp-elicitation)
