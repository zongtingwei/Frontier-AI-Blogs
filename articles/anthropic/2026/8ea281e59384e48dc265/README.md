# Claude Enterprise 的 MCP tunnels 正式可用

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-16

Claude Enterprise 当时正式提供 MCP tunnels，可连接私有网络内的 MCP 服务器而无需开放入站防火墙端口，获取权限需联系 Anthropic 客户团队。基础设施团队在网络内运行隧道软件，成员再将这些服务器用作自定义连接器。

### 用途

企业可在不新增入站端口的情况下，把内部工具和数据服务接入 Claude，并由基础设施团队部署隧道。

### 证据与限制

HIPAA-ready 组织不可用；research preview 隧道虽可继续运行，但不会自动迁移，正式版访问还需联系客户团队。

[原文](https://claude.com/changelog/mcp-tunnels-is-generally-available)
