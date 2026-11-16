---
article_id: eb8cb324896ea30ff48a
source_content_hash: abda566c28da391c5975ec2dcee037b6c2d1cafb26ddaf50cfa97081a5d6910f
generated_at: '2026-11-16T12:53:45+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: abda566c28da391c5975
source_anchor: sync additional LDAP attributes into Custom User Fields
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:45+00:00'
  source_content_hash: abda566c28da391c5975ec2dcee037b6c2d1cafb26ddaf50cfa97081a5d6910f
  reading_scope: full_text
---

# GADS 4.3.0 支持同步更多 LDAP 属性到自定义用户字段

博客介绍 Google Apps Directory Sync（GADS）4.3.0，可将更多 LDAP 属性同步到 Custom User Fields，用于 SAML SSO 或更丰富的用户资料，例如把账户 ID 从 LDAP 同步到自定义字段供 SAML 应用使用。版本还修复了群组权限、城市字段和换行群组描述问题；4.3.0随后因缺陷回滚，修复版为4.3.2。

**阅读价值：**管理员可用 LDAP 属性填充自定义字段并支持 SSO 配置，同时获得所列同步问题修复。

**证据与限制：**原文说明4.3.0曾因缺陷回滚，实际应下载4.3.2；功能面向管理员，且需要按帮助中心和下载页面操作。

[原文](https://workspaceupdates.googleblog.com/2016/06/google-apps-directory-sync-v430-sync.html)
