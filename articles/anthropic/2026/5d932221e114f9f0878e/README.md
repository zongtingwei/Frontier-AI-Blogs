# 托管 MCP 服务器支持文件传输

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-16

博客介绍，Claude Desktop 当时可在第三方 managedMcpServers 的 http 服务器之间发送会话文件并保存回传文件，但 SSH 和 WSL 会话除外。发送与保存默认均关闭，分别由 mcpFileUploadsEnabled 和 mcpFileDownloadsEnabled 开启，且每项设置会同时作用于全部此类服务器；功能要求 Desktop 19.28495.1 或更高版本。

### 用途

管理员可据此配置桌面端与托管 MCP 服务器的文件交换，并在启用前统一检查服务器信任范围。

### 证据与限制

任一开关都会覆盖所有相关服务器，因此仅适合管理员信任每一台服务器的部署；SSH、WSL 会话和旧版本不适用。

[原文](https://claude.com/changelog/desktop-3p-mcp-file-transfers)
