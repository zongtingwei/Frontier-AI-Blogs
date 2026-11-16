---
article_id: 15d7a49d9126c0db14a8
source_content_hash: 88fcaed77261d1354ff57a88be5d501e9afdee9bd1e96bb33793b67cc0f52de7
generated_at: '2026-11-16T13:13:21+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 88fcaed77261d1354ff5
source_anchor: When an individual receives an email in Gmail with flight, hotel, restaurant,
  or ticketed event information
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:21+00:00'
  source_content_hash: 88fcaed77261d1354ff57a88be5d501e9afdee9bd1e96bb33793b67cc0f52de7
  reading_scope: full_text
---

# Gmail 邮件中的旅行和活动信息可自动加入 Google 日历

博客介绍 Gmail 与 Google Calendar 的联动：收到航班、酒店、餐厅或购票活动信息的邮件后，相关事件会自动加入日历，并可包含航班号和办理登机时间等信息；如果之后收到航班延误或预订变更邮件，日历事件也会更新。该功能当时默认在桌面端及 iOS、Android 移动端启用，但不适用于 Google Apps for Government 域名。日历所有者可删除单个事件、调整可见性或关闭功能，默认情况下这些事件仅对所有者可见，拥有委派访问权限的人不会看到。

**阅读价值：**适合需要集中管理商务旅行和活动安排的用户，减少从确认邮件手动复制日期、地点和行程信息的工作。

**证据与限制：**政府域名不提供该功能；事件默认仅日历所有者可见，委派访问者不可见。原文描述的是当时计划逐步发布到 Rapid release 和 Scheduled release，未给出最终覆盖时间。

[原文](https://workspaceupdates.googleblog.com/2015/08/save-time-planning-business-travel-and.html)
