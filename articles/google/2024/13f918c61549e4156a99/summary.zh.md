---
article_id: 13f918c61549e4156a99
source_content_hash: b2222ef7d42b5cca97408d5c347b6384683d378f9b9971e44c3953cbbee99410
generated_at: '2026-11-16T11:40:07+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b2222ef7d42b5cca9740
source_anchor: New and existing events from Gmail that are scheduled for a future
  date
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:40:07+00:00'
  source_content_hash: b2222ef7d42b5cca97408d5c347b6384683d378f9b9971e44c3953cbbee99410
  reading_scope: full_text
---

# Calendar API 区分来自 Gmail 的日历事件

自2024年5月30日起，未来日期的 Gmail 创建事件在 Calendar API 中使用 eventType“fromGmail”，组织者显示为邮件收件人，并支持 Events.list 和 Events.watch 按该类型筛选。客户端可能以不同样式显示并提供原始邮件链接。

**阅读价值：**开发者可据此识别邮件导入事件、调整筛选逻辑，并避免对 fromGmail 事件执行受限更新。当前仅允许更新 reminders、colorId、visibility、status 和 extendedProperties。

**证据与限制：**原文称该变更按域逐步发布；过滤 eventType“default”将不再返回从邮件提取的事件。用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2024/05/google-calendar-api-event-type-fromgmail.html)
