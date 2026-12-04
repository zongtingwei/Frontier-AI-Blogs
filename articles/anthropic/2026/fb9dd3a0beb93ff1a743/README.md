# Claude Managed Agents 支持自托管工具执行沙箱

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-19

博客介绍，Claude Managed Agents 当时可在用户控制的沙箱中运行工具，而非使用 Anthropic 基础设施执行；工具及其使用的文件运行在用户配置的环境中，但代理循环仍留在 Anthropic 基础设施上。沙箱可部署在自有基础设施，或由 Cloudflare、Daytona、Modal、Vercel 等托管服务商处理计算和隔离；该功能当时为公开测试版，可从 Claude Console 的 Environments 页面创建。

### 用途

团队可在保持托管代理循环的同时，自行选择工具执行环境及其计算和隔离方式。

### 证据与限制

当时处于公开测试阶段，且代理循环并非自托管；博客未提供性能、安全评估或具体配置步骤。

[原文](https://claude.com/changelog/managed-agents-self-hosted-sandboxes)
