---
article_id: 45632bc0010f82746c97
source_content_hash: 5fb9f0c554cf9402427f200b4b931fc75ddb39256913e3382f5a78b7145651bf
generated_at: '2026-12-04T12:17:29+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5fb9f0c554cf9402427f
source_anchor: Organizations on the Claude Platform can now encrypt certain data at
  rest with a key they own
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:28+00:00'
  source_content_hash: 5fb9f0c554cf9402427f200b4b931fc75ddb39256913e3382f5a78b7145651bf
  reading_scope: full_text
---

# Claude Platform 支持客户管理的静态数据加密密钥

博客介绍，Claude Platform 组织可用自有 AWS KMS 或 Google Cloud KMS 密钥加密特定静态数据，并在自己的 KMS 中轮换、撤销密钥及记录密钥操作。CMEK 覆盖 Claude API 和 Claude Console；取得访问资格后，管理员可在 Console 或通过 Admin API 为各工作区绑定密钥。

**阅读价值：**组织可在支持的工作区自行管理密钥生命周期和操作日志，并按工作区部署 CMEK。

**证据与限制：**仅覆盖“特定”静态数据及两家指定 KMS，访问需联系 Anthropic 客户团队；撤销密钥的具体影响须查 CMEK 文档，未绑定密钥的工作区不受影响。

[原文](https://claude.com/changelog/customer-managed-keys-claude-platform)
