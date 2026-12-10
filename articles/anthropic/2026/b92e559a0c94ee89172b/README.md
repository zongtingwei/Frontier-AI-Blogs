# IP Allowlist API 推出测试版

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-09

博客介绍当时可通过 Admin API 读取和替换组织的 IP 允许列表：先使用 GET /v1/organizations/ip_allowlist，并携带 admin-ip-allowlist-2026-10-22 测试版标头读取当前列表。该 API 面向符合条件的 Claude Enterprise 与 Claude Console 组织。

### 用途

为企业将 IP 允许列表读取和替换纳入管理自动化提供明确端点、请求标头及文档入口。

### 证据与限制

功能当时处于 beta，仅适用于符合条件的组织，且测试期间可能变化；原文未说明其他操作方法或稳定性承诺。

[原文](https://claude.com/changelog/ip-allowlist-api-beta)
