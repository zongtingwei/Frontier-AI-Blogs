---
article_id: fb0bce1fad1fdc47d82e
source_content_hash: 67d22a864356ef88bad6d1804cce47bbc33c5fcbba8e10c0e38a9f7f071a2ab8
generated_at: '2026-11-16T12:50:37+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 67d22a864356ef88bad6
source_anchor: When a moderator adds a group, group members are automatically added
  to the community
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:37+00:00'
  source_content_hash: 67d22a864356ef88bad6d1804cce47bbc33c5fcbba8e10c0e38a9f7f071a2ab8
  reading_scope: full_text
---

# 向受域限制的 Google+ 社区添加用户和群组

博客介绍可直接将用户和 Google Groups 添加为 Google+ Communities 成员；添加群组后，其成员会自动加入，后续群组成员变化也会同步到社区。功能默认关闭，管理员可按用户、组织单位或整个域启用，并通过 Admin console 配置权限。

**阅读价值：**适合按组织群组批量维护社区成员，减少逐个添加用户的管理工作。

**证据与限制：**仅支持受域限制的社区；社区外域用户、群组及成员不会被添加，被社区封禁的用户也不会加入。功能当时默认关闭，需管理员授予相应权限或开启设置。

[原文](https://workspaceupdates.googleblog.com/2018/08/add-users-and-google-groups-to-domain.html)
