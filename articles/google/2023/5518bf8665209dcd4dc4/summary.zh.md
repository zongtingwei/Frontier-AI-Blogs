---
article_id: 5518bf8665209dcd4dc4
source_content_hash: 68de355892cb93bb44d0c4aa2582a32b39f97d97c9d7fc63ef413f7d83df44cb
generated_at: '2026-11-16T11:43:14+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 68de355892cb93bb44d0
source_anchor: Developers can use the API to read and write this information and synchronize
  users’ availability with external systems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:14+00:00'
  source_content_hash: 68de355892cb93bb44d0c4aa2582a32b39f97d97c9d7fc63ef413f7d83df44cb
  reading_scope: full_text
---

# Calendar API 读写外出办公与专注时间事件

Google Calendar API 扩展了对 Out of Office 和 Focus Time 事件的读写能力，开发者可将用户可用性与外部系统同步，例如根据休假申请自动创建外出事件，或为培训自动安排专注时间。API 还支持读取特定事件类型、设置自动拒绝会议和免打扰状态；更新后事件会返回完整属性及实际用户作为组织者。

**阅读价值：**可将 HR、培训、工位等系统与日历状态联动，减少用户在多个系统中重复录入。

**证据与限制：**开发者需要使用 eventType 区分普通、外出、专注时间和工作地点事件，并检查对旧返回值的隐含假设。Out of Office 与 Focus Time 的可用 Workspace 版本不同，具体范围以博客列出的版本为准。

[原文](https://workspaceupdates.googleblog.com/2023/11/calendar-api-read-write-out-of-office-and-focus-time-events.html)
