# MCP elicitation 正式可用

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-24

博客介绍，借助 elicitation，Model Context Protocol（MCP）服务器可在调用中途暂停，向用户显示表单或发送链接，再从原处继续，以便用户批准付款、删除数据等步骤。该功能当时在 Pro、Max 和 Ultra 的 Claude 与 Claude Code 正式可用，并正向 Team 和 Enterprise 组织推出，前提是服务器支持。

### 用途

可在 MCP 工具执行敏感操作前加入明确的人为确认，并在完成后延续原调用流程。

### 证据与限制

需要服务器支持 elicitation；Team 和 Enterprise 当时仍处推出阶段。在 Claude Code 终端中，服务器发出请求后会直接显示，答复方式需参阅 elicitation request 文档。

[原文](https://claude.com/changelog/mcp-elicitation)
