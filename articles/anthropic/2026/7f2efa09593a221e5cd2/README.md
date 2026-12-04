# Claude API 支持无静态密钥的工作负载身份认证

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-04

博客介绍，当时可用现有身份提供商签发的短期 OIDC 令牌认证 Claude API 工作负载，避免存储、轮换或泄露长期 API 密钥，支持 AWS IAM、Google Cloud、GitHub Actions、Kubernetes、Microsoft Entra ID、Okta 和 SPIFFE。WIF 覆盖所有 Claude API 端点，包括经 SDK 与 Claude Code 访问。在 Claude Console 配置签发方和联邦规则后，由 SDK 处理令牌交换与刷新。

### 用途

便于将既有云或 CI/CD 身份体系接入 API，减少静态凭证的存储与轮换工作。

### 证据与限制

原文未说明各提供商的配置差异、令牌有效期、迁移步骤或安全评测结果。

[原文](https://claude.com/changelog/workload-identity-federation)
