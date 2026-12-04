# 会话中修改工具定义并保留缓存

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-22

博客介绍，当时可在对话中途添加工具、修改其 schema，或将服务器工具升级到新版本，而不使提示词缓存失效。会话中途 system message 里的 `tool_addition` 块可携带完整工具定义，让长时间运行的代理继续利用已有缓存节省成本。

### 用途

适合需要在持续会话中调整工具能力、同时避免丢失既有提示词缓存收益的代理应用。

### 证据与限制

该功能当时在 Claude API 处于 beta，需使用 `inline-tools-2026-09-15` 请求头；同时使用 MCP 连接器的 `mcp-client-2026-09-15` 请求头时，定义可以是 MCP 工具集。

[原文](https://claude.com/changelog/tools-in-mid-conversation-system-messages)
