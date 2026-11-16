---
article_id: 7d9c454a0fcfa0440b52
source_content_hash: 917de307f5a8d4f0824feb1eedac5f2990f06b79e27ac4c3bbef507b41b83b29
generated_at: '2026-11-16T11:38:16+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 917de307f5a8d4f0824f
source_anchor: can now see the members of the shared calendar, i.e. who their events
  are shared with.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:15+00:00'
  source_content_hash: 917de307f5a8d4f0824feb1eedac5f2990f06b79e27ac4c3bbef507b41b83b29
  reading_scope: full_text
---

# Google 共享日历允许事件编辑者查看共享成员

博客介绍，拥有“更改活动”权限的共享日历用户，此前虽能创建活动，却无法得知活动共享给了哪些用户；更新后可查看日历成员，从而了解共享对象。对于具有 writer 权限的用户，Calendar API 的 Acl.list 和 Acl.get 也可返回成员，Acl.watch 可通知成员变更。功能计划从2025年2月4日起向快速和定期发布域逐步推出，最多15天可见。

**阅读价值：**活动编辑者可在录入内容时核对共享范围，开发者也可通过 API 展示成员及追踪成员变更。

**证据与限制：**查看成员不等于管理共享权限，修改他人访问权限仍需“更改活动并管理共享”权限；公告覆盖所有 Workspace 客户、Individual 订阅者及个人 Google 账号。

[原文](https://workspaceupdates.googleblog.com/2025/02/know-who-event-is-shared-with-when-using-shared-google-calendars.html)
