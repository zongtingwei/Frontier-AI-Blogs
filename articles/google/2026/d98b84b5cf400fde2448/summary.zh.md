---
article_id: d98b84b5cf400fde2448
source_content_hash: 57d5821c51d0239958f5a23467be54158e4a7b53fd9ca343a64d7834957c3227
generated_at: '2026-11-18T03:09:37+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 57d5821c51d0239958f5
source_anchor: Now, you can configure default event durations and meeting buffers
  per calendar, and choose whether new meetings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:37+00:00'
  source_content_hash: 57d5821c51d0239958f5a23467be54158e4a7b53fd9ca343a64d7834957c3227
  reading_scope: full_text
---

# Google Calendar支持按日历设置默认5分钟会议缓冲

博客介绍将账户级Speedy meetings扩展为按日历配置的Event duration & buffer，新事件可默认晚5分钟开始、早5分钟结束或不设缓冲；例如30分钟的9:00会议可排为9:05–9:30或9:00–9:25。原Speedy meetings用户自动迁移为“提前5分钟结束”，管理员可在域或OU层设默认值，拥有相应日历权限的用户可覆盖。

**阅读价值：**便于多日历管理者、行政助理和代表人分别设置会议时长与休息间隔；用户入口为日历设置中的Event duration & buffer，管理员入口为Calendar Interop management下的Default event buffer。

**证据与限制：**发布时的逐步推送计划为：终端设置分别于2026年11月16日和12月11日起面向Rapid与Scheduled Release域，管理员设置于12月11日起面向两类域，可见性最长需15天。当时公告覆盖Workspace客户、Individual订阅者及个人Google账户。

[原文](https://workspaceupdates.googleblog.com/2026/11/schedule-meetings-with-default-buffer-google-calendar.html)
