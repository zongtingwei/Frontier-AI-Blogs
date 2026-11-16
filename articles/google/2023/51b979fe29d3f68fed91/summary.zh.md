---
article_id: 51b979fe29d3f68fed91
source_content_hash: 48bf7e62eff9de2755e8086fff30e8ae6f26126a666939fe792d0152542a9467
generated_at: '2026-11-16T11:43:48+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 48bf7e62eff9de2755e8
source_anchor: the group members are automatically added to a space and any changes
  to the group's membership
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:47+00:00'
  source_content_hash: 48bf7e62eff9de2755e8086fff30e8ae6f26126a666939fe792d0152542a9467
  reading_scope: full_text
---

# Google Chat 空间支持添加 Google Groups

Google Chat 空间管理员或具备成员管理权限的用户现在可以添加 Google Groups。群组成员会自动加入空间，之后群组成员的添加和移除也会同步到空间。管理员可限制只有群组所有者和管理员能添加群组；空间成员可见性仍遵循 Google Groups 设置。

**阅读价值：**适合批量管理空间成员，减少逐个添加或移除成员的操作；也可在创建新空间时直接加入群组。

**证据与限制：**同步方向是从 Groups 到 Chat，空间成员变化不会回写群组成员列表。部分群组及成员可能因 Google Groups 可见性设置而对空间成员不可见。该博客介绍的是 2023 年分阶段推出的功能。

[原文](https://workspaceupdates.googleblog.com/2023/09/add-google-groups-to-spaces-in-google.html)
