---
article_id: f95cd5bd116441fd7047
source_content_hash: 1ddd4c41cb1297fc789ca1dee6fa73cf6d609978bcba904e01184d78a6f6e64c
generated_at: '2026-11-16T12:45:12+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1ddd4c41cb1297fc789c
source_anchor: groups stop dynamically changing when the total number of guests in
  the event crosses 200
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:11+00:00'
  source_content_hash: 1ddd4c41cb1297fc789ca1dee6fa73cf6d609978bcba904e01184d78a6f6e64c
  reading_scope: full_text
---

# Calendar 活动将随 Google Groups 成员变动自动更新

博客介绍发送给 Google Group 成员的 Calendar 邀请会随成员加入或退出自动更新与会者列表：加入群组即被加入其所有会议，退出则从日历移除这些会议。当活动宾客总数超过 200 人时，群组动态更新停止。

**阅读价值：**帮助管理员理解基于群组的会议管理机制及 200 人上限，便于规划大型活动的邀请方式。

**证据与限制：**仅适用于 Scheduled release 渠道及 Business、Education、Government 版本，为 2013 年 12 月功能描述，且超过 200 名宾客后不再动态更新。

[原文](https://workspaceupdates.googleblog.com/2013/12/scheduled-release-calendar-events-that.html)
