---
article_id: b8313df76d6bf53766b4
source_content_hash: f72f857ba480cb5bac1d17b62ca1e56cd816007a1f305be94c764888c5413206
generated_at: '2026-11-16T11:09:25+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f72f857ba480cb5bac1d
source_anchor: meeting organizers or their delegates to decide whether or not to receive
  RSVP emails
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:25+00:00'
  source_content_hash: f72f857ba480cb5bac1d17b62ca1e56cd816007a1f305be94c764888c5413206
  reading_scope: full_text
---

# Google Calendar 新增按活动控制 RSVP 邮件回复的设置

博客介绍 Google Calendar 推出新的按活动设置“Get an email when guests respond”，允许会议组织者或其代理决定是否接收 RSVP 邮件及自动回复（如外出消息）。默认勾选；取消勾选后，使用 Google Calendar 的参会者 RSVP 状态仍显示在活动中，但第三方日历工具（如 Outlook）的 RSVP 状态不会显示，且不接收任何自动回复。该功能适合大型会议组织者；周期性活动只能对整个系列应用此设置。

**阅读价值：**大型会议组织者可关闭个人 RSVP 邮件通知，减少收件箱干扰，同时在日历活动中查看参会状态。

**证据与限制：**无管理员控制，需由组织者自行取消勾选；第三方日历工具的 RSVP 状态在关闭后不会显示；周期性活动只能整体设置。

[原文](https://workspaceupdates.googleblog.com/2026/08/suppress-email-responses-to-calendar-invitations-and-updates.html)
