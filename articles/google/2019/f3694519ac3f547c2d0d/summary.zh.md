---
article_id: f3694519ac3f547c2d0d
source_content_hash: c436051e6621cba3075dd7f19c8a1a9c9ad50b909f9960b148174d53695a3dd5
generated_at: '2026-11-16T12:42:19+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c436051e6621cba3075d
source_anchor: Rooms will no longer accept two Calendar events that overlap in time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:18+00:00'
  source_content_hash: c436051e6621cba3075dd7f19c8a1a9c9ad50b909f9960b148174d53695a3dd5
  reading_scope: full_text
---

# Google Calendar 会议室防重复预订

博客介绍 Calendar 行为变更：会议室不再接受时间重叠的两个日程。此前有资源管理权限者可直接在会议室日历创建日程，即使该时段已被占用；此后若会议室已接受其他会议，同时间的直接预订将被自动拒绝。该变更仅影响未来预订，2019 年 4 月 15 日起全面推出并默认开启。

**阅读价值：**说明会议室冲突拒绝机制及两种变通方案：长时段占用的分场处理，或完全关闭自动应答改为手动接受。

**证据与限制：**仅影响变更后的预订，已有日程不受影响；如需保留重复预订需手动关闭房间自动应答。

[原文](https://workspaceupdates.googleblog.com/2019/04/avoid-double-booking-rooms-in-calendar.html)
