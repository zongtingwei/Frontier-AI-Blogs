---
article_id: 45bdfba7dd7c40f59bc1
source_content_hash: 4ef6aecd264fc9af7b19c81f9571ad97666ba195352719147270d519882f0cd2
generated_at: '2026-11-16T12:43:12+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4ef6aecd264fc9af7b19
source_anchor: we’re rolling out the support for event details in availability lookups
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:12+00:00'
  source_content_hash: 4ef6aecd264fc9af7b19c81f9571ad97666ba195352719147270d519882f0cd2
  reading_scope: full_text
---

# Calendar Interop 支持在可用性查询中共享活动详情

博客介绍 Google Calendar Interop 与 Microsoft Exchange 的互操作新增活动详情支持：管理员可选择在用户使用 Calendar 的“查找时间”或 Outlook 的日程安排助手时共享活动标题、地点和嘉宾回复状态。博客还提到近期改进了身份验证机制，使用该功能可能需用凭据生成工具重新生成 Exchange 凭据并更新可用性地址空间。

**阅读价值：**管理员可了解启用活动详情共享所需的配置步骤，包括凭据重新生成和可用性地址空间更新，改善 G Suite 与 Exchange 共存环境下的跨系统日程协调。

**证据与限制：**属于管理员可选择启用的功能，需可能重新生成 Exchange 凭据；面向所有 G Suite 版本，完整推送1至3天，影响管理员和所有最终用户。

[原文](https://workspaceupdates.googleblog.com/2018/04/event-details-now-supported-by-calendar.html)
