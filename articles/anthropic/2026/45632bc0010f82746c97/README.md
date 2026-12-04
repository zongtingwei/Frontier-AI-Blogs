# Claude Platform 支持客户管理的静态数据加密密钥

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-01

博客介绍，Claude Platform 组织可用自有 AWS KMS 或 Google Cloud KMS 密钥加密特定静态数据，并在自己的 KMS 中轮换、撤销密钥及记录密钥操作。CMEK 覆盖 Claude API 和 Claude Console；取得访问资格后，管理员可在 Console 或通过 Admin API 为各工作区绑定密钥。

### 用途

组织可在支持的工作区自行管理密钥生命周期和操作日志，并按工作区部署 CMEK。

### 证据与限制

仅覆盖“特定”静态数据及两家指定 KMS，访问需联系 Anthropic 客户团队；撤销密钥的具体影响须查 CMEK 文档，未绑定密钥的工作区不受影响。

[原文](https://claude.com/changelog/customer-managed-keys-claude-platform)
