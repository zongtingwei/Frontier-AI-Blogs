---
article_id: e2fa4eb774320f43c4ca
source_content_hash: 804c6145a4f1a7ea18cca0525f12fb5989ee122fd8c4b36634ee8bec6bebdee8
generated_at: '2026-12-19T06:29:37+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 804c6145a4f1a7ea18cc
source_anchor: When a tool on a remote Model Context Protocol (MCP) server returns
  an image in its result
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:37+00:00'
  source_content_hash: 804c6145a4f1a7ea18cca0525f12fb5989ee122fd8c4b36634ee8bec6bebdee8
  reading_scope: full_text
---

# Claude 支持查看 MCP 连接器返回的图像

博客介绍，远程 MCP 服务器的工具在结果中返回图像时，MCP 连接器会把图像传给 Claude；此前 Claude 只能看到“工具返回了图像”的文字提示。该功能当时面向直接从 Messages API 连接远程 MCP 服务器的开发者进行 beta 测试，启用时只发送 mcp-client-2026-11-21 作为唯一的 MCP beta 标头。

**阅读价值：**供使用 Messages API 和远程 MCP 的开发者判断工具图像能否进入模型上下文，并按指定标头启用测试。

**证据与限制：**仅说明上述直连方式，且当时处于 beta；博客未说明其他客户端、支持的图像类型、大小限制或识别效果。

[原文](https://claude.com/changelog/mcp-tool-images-on-the-messages-api)
