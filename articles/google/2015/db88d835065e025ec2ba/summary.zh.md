---
article_id: db88d835065e025ec2ba
source_content_hash: 605d941c8fc31bd1a0ba6d05da79570a4fb756bbf33c1c9f472952da11fc02f2
generated_at: '2026-11-16T12:54:32+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 605d941c8fc31bd1a0ba
source_anchor: Recently, we introduced a new Data Transfer privilege in the Admin
  console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:32+00:00'
  source_content_hash: 605d941c8fc31bd1a0ba6d05da79570a4fb756bbf33c1c9f472952da11fc02f2
  reading_scope: full_text
---

# Admin console 新增数据传输权限

博客介绍 Admin console 新增 Data Transfer privilege。原有具备 Drive service privilege 的超级管理员和委派管理员将在一周内自动获得该权限；之后，在 Drive 区域转移数据必须同时拥有两项权限。删除用户时仍只有超级管理员可转移数据，未来还将推出需要该权限的 Data Ownership Transfer API，以便批量转移 Google 数据所有权。

**阅读价值：**便于管理员细化数据转移授权，并为未来按员工批量转移 Google 数据所有权的自动化操作准备权限基础。

**证据与限制：**这是 2015 年的官方发布说明，API 当时尚未提供；权限自动启用采用渐进式发布，可能超过三天才可见。

[原文](https://workspaceupdates.googleblog.com/2015/07/new-privilege-in-admin-console-will.html)
