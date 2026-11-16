---
article_id: 7a1661c6b4305fb636e0
source_content_hash: 17723c24be40514b793870ef858b4141885a415e6ba2e89bef6377ac0a788f71
generated_at: '2026-11-16T12:54:46+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 17723c24be40514b7938
source_anchor: The release fixed an issue where, after failing to retrieve the email
  address attribute for an account from Active Directory
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:46+00:00'
  source_content_hash: 17723c24be40514b793870ef858b4141885a415e6ba2e89bef6377ac0a788f71
  reading_scope: full_text
---

# Google Apps Password Sync 1.4 修复崩溃问题

博客介绍 Google Apps Password Sync 1.4，修复 GAPS 从 Active Directory 获取账户电子邮件地址属性失败后静默崩溃的问题。该问题当时仅在 Windows Server 2003 上被观察到，但官方仍建议无论 Windows Server 版本如何都升级。

**阅读价值：**适用于使用 GAPS 与 Active Directory 同步账户的管理员，减少特定属性读取失败导致的无提示退出。

**证据与限制：**博客仅说明问题曾在 Windows Server 2003 上观察到，未给出其他版本是否受影响或更多修复内容。

[原文](https://workspaceupdates.googleblog.com/2015/06/updated-version-of-google-apps-password.html)
