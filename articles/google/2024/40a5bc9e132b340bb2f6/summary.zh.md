---
article_id: 40a5bc9e132b340bb2f6
source_content_hash: 178f2a690feb2c253f251e156e1ecd8f557e88aa1b26a11a4057dab8c8777008
generated_at: '2026-11-16T11:39:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 178f2a690feb2c253f25
source_anchor: To ensure a birthday is never missed, we’re introducing the ability
  to create and modify birthday events in Google Calendar on Android devices
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:38+00:00'
  source_content_hash: 178f2a690feb2c253f251e156e1ecd8f557e88aa1b26a11a4057dab8c8777008
  reading_scope: full_text
---

# Google Calendar 支持直接创建生日事件

Google Calendar 现可在 Android 设备上直接创建和修改生日事件，补充了此前自动从 Google Contacts 获取生日信息但不能在日历中直接创建的限制。开发者可在 Calendar API 中使用 eventType 为“birthday”的事件，Events.list 和 Events.watch 支持相应筛选器。生日事件只支持部分事件属性，网页和 iOS 端功能将在未来提供。

**阅读价值：**适合用户直接维护生日提醒，也适合开发者在日历集成中识别、查询和监听生日事件。

**证据与限制：**生日事件不支持全部事件属性，API 调用需避免使用不受支持的字段；原文所述移动端首先为 Android，网页和 iOS 尚未在当时提供。

[原文](https://workspaceupdates.googleblog.com/2024/09/create-birthdays-in-google-calendar.html)
