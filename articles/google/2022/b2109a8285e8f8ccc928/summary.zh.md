---
article_id: b2109a8285e8f8ccc928
source_content_hash: ca11698254753129683c8d4330949c49bb73d46a831e6f8e636aae52d29924e9
generated_at: '2026-11-16T11:47:25+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ca11698254753129683c
source_anchor: We’re introducing new API functionality which allows you to automate
  the process of finding conflicting accounts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:25+00:00'
  source_content_hash: ca11698254753129683c8d4330949c49bb73d46a831e6f8e636aae52d29924e9
  reading_scope: full_text
---

# 用 UserInvitation API 迁移域名下的非托管账号

博客介绍新的 UserInvitation API 功能，可自动查找与组织域名冲突的非托管 Google 账号，并邀请用户将个人账号转换为 Google Workspace 托管账号。管理员也可继续使用 Transfer Tool 手动处理；用户接受邀请后，管理员可访问其数据并管理账号，拒绝则需重命名账号。

**阅读价值：**适合管理员和开发者按组织规则批量识别、邀请和处理非托管账号，减少手工迁移工作。

**证据与限制：**这是 2022 年 7 月的官方报告，功能仅面向列出的 Google Workspace 和 Cloud Identity 版本；Essentials、教育部分版本、Frontline、Nonprofits 及旧版 G Suite Basic/Business 不可用。

[原文](https://workspaceupdates.googleblog.com/2022/07/userinvitation-api-unmanaged-accounts.html)
