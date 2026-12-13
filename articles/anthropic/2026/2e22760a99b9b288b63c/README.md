# Claude Managed Agents 新功能：自托管沙箱与 MCP tunnels

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-19

博客介绍 Claude Managed Agents 两项更新：自托管沙箱让代理在自有基础设施或 Cloudflare、Daytona、Modal、Vercel 等托管提供商环境中执行工具，代理循环仍由 Anthropic 基础设施负责；MCP tunnels 通过部署轻量网关的单一出站连接，让代理访问私有网络内的 MCP 服务器而无需暴露公网端点。自托管沙箱为公开测试版，MCP tunnels 为研究预览版，需申请访问。

### 用途

企业用户可据此了解如何在自有安全边界内运行 Managed Agents 的工具执行与内网服务连接，选择合适的沙箱提供商并参考文档、cookbook 部署。

### 证据与限制

发布时自托管沙箱处于公开测试、MCP tunnels 处于研究预览阶段；客户案例（如 Amplitude、Clay、Rogo）为企业自述体验，功能可用性可能随后续版本变化。

[原文](https://claude.com/resources/articles/claude-managed-agents-updates)
