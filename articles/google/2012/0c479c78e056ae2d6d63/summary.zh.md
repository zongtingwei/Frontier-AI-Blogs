---
article_id: 0c479c78e056ae2d6d63
source_content_hash: 8736022a924c16b456560b82c295b0d0849363f1d451b3460a219e1db1e9de4d
generated_at: '2026-11-16T12:45:22+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8736022a924c16b45656
source_anchor: You can only restore users that have been deleted in the past five
  days.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:21+00:00'
  source_content_hash: 8736022a924c16b456560b82c295b0d0849363f1d451b3460a219e1db1e9de4d
  reading_scope: full_text
---

# Google Apps 管理控制台新增恢复已删除用户功能

博客介绍，应客户需求，管理员现可在 Google Apps 控制面板中恢复最近删除的用户，恢复后可找回大部分数据。功能有限制条件：需超级管理员权限，仅能恢复过去五天内删除的用户，且被删用户名不得与现有群组名或其他用户的邮箱地址/别名冲突，还须有可用的用户许可额度。恢复选项只在顶级组织可见。

**阅读价值：**帮助管理员了解该恢复功能的适用条件与常见错误提示，处理误删用户事故时避免因许可额度或用户名冲突导致恢复失败。

**证据与限制：**仅适用于当时 Google Apps 各版本；恢复时限为五天，超过后无法使用此功能。

[原文](https://workspaceupdates.googleblog.com/2012/06/accidentally-deleted-user-undelete-user.html)
