# Claude 支持查看 MCP 连接器返回的图像

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-18

博客介绍，远程 MCP 服务器的工具在结果中返回图像时，MCP 连接器会把图像传给 Claude；此前 Claude 只能看到“工具返回了图像”的文字提示。该功能当时面向直接从 Messages API 连接远程 MCP 服务器的开发者进行 beta 测试，启用时只发送 mcp-client-2026-11-21 作为唯一的 MCP beta 标头。

### 用途

供使用 Messages API 和远程 MCP 的开发者判断工具图像能否进入模型上下文，并按指定标头启用测试。

### 证据与限制

仅说明上述直连方式，且当时处于 beta；博客未说明其他客户端、支持的图像类型、大小限制或识别效果。

[原文](https://claude.com/changelog/mcp-tool-images-on-the-messages-api)
