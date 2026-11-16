---
article_id: 3fa8891127c3f0be4f96
source_content_hash: 6f539017b126367ed65af1fc72d07a4faf99293fe07df66dcae605a07fca3234
generated_at: '2026-11-16T12:45:02+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 6f539017b126367ed65a
source_anchor: you can now use the Chat API to promote space members to space managers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:02+00:00'
  source_content_hash: 6f539017b126367ed65af1fc72d07a4faf99293fe07df66dcae605a07fca3234
  reading_scope: full_text
---

# 通过 Google Chat API 将空间成员提升为管理者

博客介绍，Google Chat API 新增成员管理能力，开发者现在可以将空间成员提升为该空间的管理者。该功能建立在此前通过 API 创建空间、成员资格和群聊等能力之上，面向所有 Google Workspace 客户提供。管理员仍可在 Admin Console 中限制对 Google Chat 数据的访问，开发者可参考更新空间成员资格的文档。

**阅读价值：**组织可把空间角色调整接入自动化流程，用 API 管理成员晋升，适合需要程序化维护协作空间权限的应用。

**证据与限制：**博客只说明可以提升成员为管理者，没有列出更细的角色权限、批量操作限制或业务效果；功能当时已可用，但实际访问仍受管理员 API 控制设置影响。

[原文](https://workspaceupdates.googleblog.com/2024/04/update-user-membership-in-space-google-chat-api.html)
