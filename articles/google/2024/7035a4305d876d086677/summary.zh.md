---
article_id: 7035a4305d876d086677
source_content_hash: f5bcf5015fcbc13e389adb36b0a7ef5fff210384b35d03a607eedd6aa53d30f3
generated_at: '2026-11-16T11:39:36+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f5bcf5015fcbc13e389a
source_anchor: GCDS will now comply with the conflicting accounts management settings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:36+00:00'
  source_content_hash: f5bcf5015fcbc13e389adb36b0a7ef5fff210384b35d03a607eedd6aa53d30f3
  reading_scope: full_text
---

# Google Cloud Directory Sync遵循冲突账号管理设置

Google Cloud Directory Sync（GCDS）在创建新用户时遇到冲突的非托管账号，将遵循Admin console中配置的冲突账号管理设置。根据管理员配置，用户可能收到转移账号邀请；若不接受，管理员可能用托管账号替换该账号，用户会获得新的@ gmail.com地址，而原内容保留在非托管个人账号中。

**阅读价值：**可减少把用户账号迁移到企业账号时的手动处理，并让目录同步行为与组织既有管理策略一致。

**证据与限制：**实际处理结果取决于管理员在Admin console中的设置；博客未说明迁移成功率、耗时或对所有账号类型的兼容性。该功能面向所有Google Workspace客户。

[原文](https://workspaceupdates.googleblog.com/2024/09/google-cloud-directory-sync-complies-with-conflicting-account-mgmt-settings.html)
