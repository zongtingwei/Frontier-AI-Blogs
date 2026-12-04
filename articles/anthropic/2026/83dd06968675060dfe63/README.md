# 组织可统一配置 Claude Code 的 MCP 服务器

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-02

博客介绍，组织可通过 `managedMcpServers` 托管设置，让所有 Claude Code 用户从一开始使用相同的 MCP 服务器。它支持 HTTP 或 SSE 服务器，条目格式与 `.mcp.json` 相同，但指定运行命令的条目会被跳过。`allowedMcpServers` 只管用户自行添加的服务器；若要禁用某台托管服务器，应使用 `deniedMcpServers`。

### 用途

便于统一分发团队工具连接，并明确区分组织托管、用户自加和明确拒绝的服务器配置。

### 证据与限制

不支持以命令方式定义的条目；简介未给出完整配置示例、部署流程或用户本地覆盖行为。

[原文](https://claude.com/changelog/claude-code-managed-mcp-servers)
