# Claude Enterprise 管理 API 支持支出限额

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-18

博客介绍，当时 Claude Enterprise 管理员可通过 Admin API 管理成员支出限额、批准或拒绝提高限额的请求，从而接入自有审批工具，这些功能已由公开测试转为正式可用。管理员可读取每名成员的有效限额及其来源、本月迄今支出，设置或清除个人覆盖限额；该 API 仅面向 Claude Enterprise 组织，Primary Owner 需创建带支出限额权限范围的 Admin API 密钥。

### 用途

可将成员额度查询、个人覆盖和加额审批纳入企业自己的自动化审批流程，同时保留限额来源与月度支出信息。

### 证据与限制

仅适用于 Claude Enterprise 组织，并需 Primary Owner 配置相应权限的密钥；博客未提供接口端点、请求格式、默认额度或审批时效。

[原文](https://claude.com/changelog/spend-limits-api)
