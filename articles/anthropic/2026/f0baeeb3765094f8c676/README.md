# 从终端为账户添加远程 MCP 连接器

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-03

博客当时介绍，用户可运行 claude mcp add --web，提供名称和远程 MCP 服务器的 https:// 地址，将其添加为 claude.ai 账户连接器；Claude Code 通常会打开浏览器或输出链接以完成操作。连接器归属于账户，无需改变 Claude Code 配置，并可在 claude.ai 和 Claude Code 中使用。

### 用途

让用户从终端发起连接器配置，并复用账户级连接器，减少两处产品的重复设置。

### 证据与限制

--web 当时仅面向符合条件的设置中、以 claude.ai 登录的 Pro、Max、Ultra、Team 和 Enterprise 用户；Team 与 Enterprise 用户只能连接组织已添加的服务器，其他服务器需由 Owner 添加。

[原文](https://claude.com/changelog/add-connectors-from-your-terminal)
