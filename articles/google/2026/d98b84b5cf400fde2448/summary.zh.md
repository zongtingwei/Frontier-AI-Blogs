---
article_id: d98b84b5cf400fde2448
source_content_hash: 3b438b46030434ab930d96713e2870f0ab5229fc45550337b26a1133c86150e8
generated_at: '2026-12-23T04:37:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3b438b46030434ab930d
source_anchor: you can configure default event durations and meeting buffers per calendar
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T04:37:19+00:00'
  source_content_hash: 3b438b46030434ab930d96713e2870f0ab5229fc45550337b26a1133c86150e8
  reading_scope: full_text
---

# Google Calendar 推出按日历设置默认会议时长与5分钟缓冲

博客介绍 Google Calendar 将原账号级 Speedy meetings 设置扩展为按日历配置的 Event duration & buffer 设置，可选新会议自动晚5分钟开始（如9:00时段的30分钟会议排为9:05–9:30）、早5分钟结束（9:00–9:25）或不设缓冲。管理员可在 Admin console 按域名或组织部门设置组织默认缓冲，用户可针对自己拥有或管理的每个日历单独覆盖默认值；原先启用 Speedy meetings 的用户默认迁移到“早5分钟结束”选项。用户设置路径为 Settings > Settings for my calendars > [日历名] > Event duration & buffer。

**阅读价值：**管理员可据此为组织配置统一默认缓冲，行政助理、代理人及管理多个日历的用户可为不同日历定制会议时长，避免日程连排无休息。

**证据与限制：**该功能当时面向所有 Google Workspace 客户、Workspace Individual 订阅者及个人 Google 账号用户；按日历配置需拥有该日历的 Make changes and manage sharing 权限；仅在网页版 Google Calendar 配置，且用户端与管理员端分批上线。

[原文](https://workspaceupdates.googleblog.com/2026/11/schedule-meetings-with-default-buffer-google-calendar.html)
