# Claude Tag API 支持用代码管理 Slack 设置

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-23

博客当时介绍，Claude Tag API 可从自有系统管理 Claude Tag，包括经审批流程逐频道启用 Claude、将配置纳入版本控制，以及审计各 Slack 频道的适用设置及其来源。`/v1/organizations/claude_tag/` 端点当时面向 Claude Enterprise 提供测试版，需使用 `experimental-claude-tag-2026-10-21` 请求头。Primary Owner 在 claude.ai 创建带 `read:claude_tag` 或 `write:claude_tag` 范围的 Admin API key；当时不支持 Claude Console 组织。

### 用途

便于把 Slack 频道配置接入审批、版本控制和审计流程，并追溯每项设置的来源。

### 证据与限制

端点处于测试版且仅限 Claude Enterprise，不适用于 Claude Console 组织；密钥创建和读写操作受所有者身份及权限范围限制。

[原文](https://claude.com/changelog/claude-tag-api)
