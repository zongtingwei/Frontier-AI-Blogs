---
article_id: 76b47b5f62f1a3b11c2e
source_content_hash: dd60b02d99ea9013d9ca5fb7d1cab21e73ef67ea77fa37d3abddd1406cf422e4
generated_at: '2026-11-16T12:54:27+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: dd60b02d99ea9013d9ca
source_anchor: Fixed an issue where GADS wasn't updating the a user’s primary organization
  value
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:27+00:00'
  source_content_hash: dd60b02d99ea9013d9ca5fb7d1cab21e73ef67ea77fa37d3abddd1406cf422e4
  reading_scope: full_text
---

# Google Apps Directory Sync v4.2.1 更新

官方介绍了 Google Apps Directory Sync（GADS）v4.2.1，修复了主组织值未更新的问题：当原主组织已存在但并非由 GADS 创建时，系统现在可以更新它。同时修复了许可证同步配置中自定义邮箱地址属性无法保存的问题。该版本面向 Rapid release 和 Scheduled release，预计1至3天完成可见性 rollout，管理员需要下载最新版。

**阅读价值：**适合 Google Apps 管理员修复目录同步中的组织信息和自定义邮箱属性问题，并按需更新 GADS。

**证据与限制：**这是当时的版本更新说明，仅列出两个修复项；博客未提供其他改动、兼容性细节或实际修复效果数据。

[原文](https://workspaceupdates.googleblog.com/2016/03/updated-version-v421-of-google-apps.html)
