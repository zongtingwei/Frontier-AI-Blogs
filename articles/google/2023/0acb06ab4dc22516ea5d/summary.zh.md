---
article_id: 0acb06ab4dc22516ea5d
source_content_hash: 8d54fc074ec4837ed222420c17cb77e89e589a68bb5113b8d6f3d26ddb4bcdc5
generated_at: '2026-11-16T11:46:18+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 8d54fc074ec4837ed222
source_anchor: Starting today, all content managers will have the ability to share
  folders by default
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:18+00:00'
  source_content_hash: 8d54fc074ec4837ed222420c17cb77e89e589a68bb5113b8d6f3d26ddb4bcdc5
  reading_scope: full_text
---

# 共享云端硬盘内容管理者默认可共享文件夹

博客介绍一项共享云端硬盘设置：内容管理者现在默认可共享文件夹，同时保留编辑、整理和删除内容的权限。该默认设置只自动应用于新建共享云端硬盘，现有云端硬盘仍保持原行为；管理员可在控制台关闭，开发者也可通过 Drive API 批量更新。

**阅读价值：**适合管理员调整共享云端硬盘的数据访问流程，也便于开发者用脚本或 GAM 批量迁移旧设置。

**证据与限制：**这是当时的 Google Workspace 功能公告；新设置只影响新建共享云端硬盘，旧云端硬盘需单独更新。功能不适用于 Business Starter、Frontline、旧版 G Suite Basic 和个人 Google 账户。

[原文](https://workspaceupdates.googleblog.com/2023/02/allow-disallow-content-managers-share-folders-default-setting.html)
