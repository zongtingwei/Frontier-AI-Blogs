# Claude Managed Agents 测试支持 MCP Tasks

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-09

博客当时介绍，MCP 服务器可将调用作为 MCP Task 后台运行，最长 24 小时，同时代理继续工作并回复消息，任务结束后结果返回代理。创建会话时须将 async_tools 设为启用。该测试功能面向 Claude API、AWS 上的 Claude Platform 和 Google Cloud 上由 Anthropic 管理的 Claude Models 的合资格模型。

### 用途

开发者可把耗时工具调用转为后台任务，在保持会话响应的同时接收完成结果。

### 证据与限制

MCP 服务器须支持 MCP Tasks 扩展及 2026-07-28 协议版本；任务运行期间持续计入会话运行时长费用，且仅适用于合资格模型。

[原文](https://claude.com/changelog/mcp-tasks-on-claude-managed-agents)
