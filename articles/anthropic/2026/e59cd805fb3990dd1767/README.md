# Workload Authorization Grant 开放 beta 测试

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-08

博客当时介绍，Workload Authorization Grant（WAG）基于 OAuth 开放标准，可为每个 agent 分配独立短期凭据，便于跨系统追踪，并能在不更换共享密钥的情况下切断单个 agent。用户可在 Claude Tag 的“Admin settings > Claude Tag > Federated agent access”中连接 OAuth 授权服务器开始使用。

### 用途

适用于需要按 agent 区分身份、审计跨系统活动并单独撤销访问权限的部署。

### 证据与限制

WAG 当时在 Claude Tag 中为公开 beta，在 Claude Managed Agents 中为需申请访问权限的私密 beta。

[原文](https://claude.com/changelog/workload-authorization-grant-beta)
