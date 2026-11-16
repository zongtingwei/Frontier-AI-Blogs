---
article_id: d1579c3829f2a5701877
source_content_hash: e725408ca95cc1b889199fb54e710997bf4dd27a2e9eb30db00eff98f2fd7765
generated_at: '2026-11-16T12:45:32+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e725408ca95cc1b88919
source_anchor: synchronize their users' passwords from Active Directory to Google
  Apps as they are changed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:31+00:00'
  source_content_hash: e725408ca95cc1b889199fb54e710997bf4dd27a2e9eb30db00eff98f2fd7765
  reading_scope: full_text
---

# 新产品：Google Apps Password Sync for Active Directory

博客介绍当时发布的新产品 Google Apps Password Sync，允许管理员在用户更改密码时将 Active Directory 中的密码实时同步到 Google Apps，无需等待定时同步。密码除存储在 Active Directory 和 Google Apps 外不保存在任何地方，传输时经哈希和加密处理；每台服务器安装仅需几分钟。适用于 Google Apps for Business、Government 和 Education 版本，语言仅支持英文。

**阅读价值：**供管理员评估是否采用该工具统一本地与云端密码管理，并了解其安装成本与安全特性。

**证据与限制：**当时适用版本有限，且仅提供英文界面；博客未涉及具体技术实现细节。

[原文](https://workspaceupdates.googleblog.com/2012/05/new-product-google-apps-password-sync.html)
