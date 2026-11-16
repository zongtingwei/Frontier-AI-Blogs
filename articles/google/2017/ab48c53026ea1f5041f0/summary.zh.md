---
article_id: ab48c53026ea1f5041f0
source_content_hash: e410035a69ad0c8664309899112d614915569ae61b13d3c84316e52da4cf6e73
generated_at: '2026-11-16T12:53:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: e410035a69ad0c866430
source_anchor: When you delete a user, you can choose to transfer their future events
  to a new owner
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:34+00:00'
  source_content_hash: e410035a69ad0c8664309899112d614915569ae61b13d3c84316e52da4cf6e73
  reading_scope: full_text
---

# 管理离职员工 Google Calendar 未来活动

博客介绍 Admin console 中管理离职员工日历活动的新工具。删除用户时，管理员可将未来活动转给新负责人，并选择释放所占资源；若不转移，可选择在删除 21 天后自动取消该员工的未来活动。用户删除后或账号暂停期间，也能在 Manage User Data 中手动转移、取消活动或释放资源，并可通过 Data Transfer API 转移所有权。

**阅读价值：**管理员可把员工离职处理纳入退出流程，避免未来会议无人管理或会议室等资源继续被过期活动占用。

**证据与限制：**功能仅向 Super Admin 或拥有 Data Transfer 权限的管理员开放；自动取消的 21 天规则和发布状态属于当时说明，博客未讨论例外情况或恢复机制。

[原文](https://workspaceupdates.googleblog.com/2017/09/admin-console-tools-to-better-manage.html)
