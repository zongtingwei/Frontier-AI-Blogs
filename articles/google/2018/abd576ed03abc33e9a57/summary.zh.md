---
article_id: abd576ed03abc33e9a57
source_content_hash: ff7edb0f728f5924bd0469cf7c8083127f9e155bec5f7a07901646a64fca43fd
generated_at: '2026-11-16T12:52:54+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ff7edb0f728f5924bd04
source_anchor: users who don’t use Calendar will now always be sent an email when
  an event is created
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:52:54+00:00'
  source_content_hash: ff7edb0f728f5924bd0469cf7c8083127f9e155bec5f7a07901646a64fca43fd
  reading_scope: full_text
---

# 非 Google Calendar 用户将始终通过邮件收到日历更新

博客宣布 Google Calendar 更改对不使用 Google Calendar 的与会者的通知方式：事件创建、更新或删除时，这类用户将始终收到邮件通知，因为部分日历系统此前不会在无邮件情况下更新信息，导致事件信息过时。创建或更改事件时的"不发送通知"选项仅适用于 Google Calendar 用户，其日历无论如何都会保持同步；Calendar API 也新增 sendUpdates 参数支持此功能。

**阅读价值：**帮助组织了解跨日历系统协作时事件更新的送达机制变化，开发者可参考 sendUpdates 参数文档。

**证据与限制：**描述2018年行为，适用于 G Suite 各版本；Scheduled Release 晚于 Rapid Release 两周推出。

[原文](https://workspaceupdates.googleblog.com/2018/10/non-google-calendar-users-receive-email-updates.html)
