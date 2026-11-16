# Google Vault审计日志整合到 Admin Console

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-12-04

博客介绍 Google Vault 审计日志正式整合到 Admin Console，可与 Gmail、Google Drive 等 Workspace 应用的审计日志并列访问。博客还预告从次年 1 月起可通过 Reports API 访问 Vault 审计日志，以便主动监控域内 Vault 使用情况；日志时长、访问权限和可见性保持不变。

### 用途

管理员可在统一位置检索和监控 Vault 活动，并为后续通过 Reports API 建立域级监控流程做准备。

### 证据与限制

Reports API 能力在博客发布时尚未可用，发布时间只表述为次年 1 月；访问仍需要“manage audits”权限，且仅向支持 Vault 的版本或加购许可提供。

[原文](https://workspaceupdates.googleblog.com/2023/12/google-vault-logs-in-the-admin-console.html)
