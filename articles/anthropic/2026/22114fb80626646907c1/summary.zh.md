---
article_id: 22114fb80626646907c1
source_content_hash: 7a07d203373e6396b597c15d1957023e20300743e0d268f17d7d478b949a5b43
generated_at: '2026-12-15T03:52:11+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 7a07d203373e6396b597
source_anchor: Both providers are available starting in Claude Desktop version 19.9903.0
  for organizations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:52:11+00:00'
  source_content_hash: 7a07d203373e6396b597c15d1957023e20300743e0d268f17d7d478b949a5b43
  reading_scope: full_text
---

# Claude Desktop 新增 AWS 与 Google Cloud 推理服务商

博客介绍，Claude Desktop on third-party (3P) 当时新增 Claude Platform on AWS 和 Claude Models on Google Cloud (Anthropic managed) 两种推理服务商选择，可将 inferenceProvider 分别设为 anthropicAws 或 anthropicGoogleCloud。两者从桌面版 19.9903.0 起提供，适用于通过自配置服务商路由模型推理的组织。

**阅读价值：**为采用第三方推理架构的组织提供直接的服务商名称、配置键值及最低桌面版本，便于核对部署设置。

**证据与限制：**仅适用于组织自行配置推理路由的第三方版桌面客户端；博客没有比较两个服务商的性能、价格、地区或迁移成本。

[原文](https://claude.com/changelog/desktop-two-new-inference-providers)
