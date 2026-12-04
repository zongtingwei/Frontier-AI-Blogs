# Compliance API 支持管理员自助启用

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-05

符合条件的独立 Claude API 或 Claude Platform on AWS 组织管理员，当时可在 Claude Console 的 Compliance 页面自行正式启用 Compliance API，无需联系 Anthropic 客户团队；启用立即生效并同时开启审计日志。随后需在 Claude API 创建新的 Admin API key，只有启用后创建的密钥才能读取 Activity Feed。

### 用途

管理员可独立完成合规接口和审计日志配置，并明确读取活动记录所需的密钥创建顺序。

### 证据与限制

自助启用仅适用于符合条件的指定组织；读取聊天、文件和项目还需要 Claude Enterprise 组织，博客未说明具体资格审核方式。

[原文](https://claude.com/changelog/compliance-api-self-serve)
