---
article_id: 64e3ba951bebb19c0435
source_content_hash: b7a7faf94396f12734abd7b3e5020f255f200c75b37c9505f9b154d325a5bdd7
generated_at: '2026-11-16T11:52:45+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: b7a7faf94396f12734ab
source_anchor: giving customers direct control of encryption keys and the identity
  provider
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:44+00:00'
  source_content_hash: b7a7faf94396f12734abd7b3e5020f255f200c75b37c9505f9b154d325a5bdd7
  reading_scope: full_text
---

# Google Workspace 客户端加密 beta：密钥由客户掌控

博客宣布 Google Workspace Client-side encryption 进入 beta，面向 Enterprise Plus 和 Education Plus 客户，先覆盖 Google Drive、Docs、Sheets、Slides 及 Drive 中全部文件类型，Gmail、Meet、Calendar 在后续路线图中，Meet 支持计划于当年秋季推出。该功能让客户直接掌控加密密钥和访问密钥的身份提供方，客户需选择 Flowcrypt、Futurex、Thales 或 Virtru 之一作为密钥访问服务伙伴，也可等待官方发布自建密钥服务的 API 规范。

**阅读价值：**管理员可了解客户端加密的工作方式、适用套餐与申请 beta 的途径，用于满足 ITAR、CJIS 等合规或数据主权需求；启用后 Google 无法解读客户数据。

**证据与限制：**当时处于 beta 阶段，需通过表单申请；不适用于 Essentials、Business Starter/Standard/Plus 等多类套餐；Gmail、Meet、Calendar 支持当时尚未上线。

[原文](https://workspaceupdates.googleblog.com/2021/06/client-side-encryption-google-workspace-beta.html)
