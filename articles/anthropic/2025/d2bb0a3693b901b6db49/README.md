# Claude Code 支持远程 MCP 服务器

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-18

文章宣布 Claude Code 当时加入远程 MCP 支持，可读取第三方服务暴露的工具和资源，并在服务中执行操作，无需自行维护本地服务器。文中以 Sentry 错误调试和 Linear 项目上下文为例，说明开发者如何在终端内衔接编码与项目工作；远程服务由供应商维护，并通过原生 OAuth 接入账户。

### 用途

适合希望把问题追踪、知识库和开发工具纳入编码流程的团队，可参考远程服务接入与认证方式来减少维护负担。

### 证据与限制

文章未给出兼容性清单、可靠性测试或安全审计结果；供应商负责运维与使用 OAuth，并不等于所有远程服务都具备相同安全性和可用性。

[原文](https://claude.com/resources/articles/claude-code-remote-mcp)
