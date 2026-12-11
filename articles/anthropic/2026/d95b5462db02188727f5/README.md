# 通过 Admin API 审核连接器请求

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-09

博客当时介绍，管理员可用 Admin API 列出组织连接器及请求并查看申请人，也可批准、拒绝请求，或在拒绝时阻止该连接器。读取接口支持 read:connectors、read:org_audit 或 read:compliance_org_data 权限范围，写入需 write:connector_requests。API 还支持设置和移除阻止项，所有变更都会记录到合规活动源。

### 用途

便于组织将连接器请求审核、阻止策略和合规留痕纳入自动化管理流程。

### 证据与限制

这些连接器端点当时仅在 Enterprise 计划中处于 beta，HIPAA 组织不在适用范围内。

[原文](https://claude.com/changelog/admins-can-now-audit-connectors)
