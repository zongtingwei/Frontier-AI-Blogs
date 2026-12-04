---
article_id: 7f2efa09593a221e5cd2
source_content_hash: 27f8d3dd46dd90140a15dfa0473cb744536d1f3e4dd323fc34a8b2a67b272333
generated_at: '2026-12-04T12:17:35+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 27f8d3dd46dd90140a15
source_anchor: so there's no long-lived API key to store, rotate, or leak
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:35+00:00'
  source_content_hash: 27f8d3dd46dd90140a15dfa0473cb744536d1f3e4dd323fc34a8b2a67b272333
  reading_scope: full_text
---

# Claude API 支持无静态密钥的工作负载身份认证

博客介绍，当时可用现有身份提供商签发的短期 OIDC 令牌认证 Claude API 工作负载，避免存储、轮换或泄露长期 API 密钥，支持 AWS IAM、Google Cloud、GitHub Actions、Kubernetes、Microsoft Entra ID、Okta 和 SPIFFE。WIF 覆盖所有 Claude API 端点，包括经 SDK 与 Claude Code 访问。在 Claude Console 配置签发方和联邦规则后，由 SDK 处理令牌交换与刷新。

**阅读价值：**便于将既有云或 CI/CD 身份体系接入 API，减少静态凭证的存储与轮换工作。

**证据与限制：**原文未说明各提供商的配置差异、令牌有效期、迁移步骤或安全评测结果。

[原文](https://claude.com/changelog/workload-identity-federation)
