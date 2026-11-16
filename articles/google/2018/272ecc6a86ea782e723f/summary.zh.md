---
article_id: 272ecc6a86ea782e723f
source_content_hash: badc9e8e900d1ccc64e96184f743941b56d488c2d855592d165f41033e7ef7ee
generated_at: '2026-11-16T12:54:00+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: badc9e8e900d1ccc64e9
source_anchor: suggest rooms for your meetings based on the locations of the guests
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:59+00:00'
  source_content_hash: badc9e8e900d1ccc64e96184f743941b56d488c2d855592d165f41033e7ef7ee
  reading_scope: full_text
---

# Google Calendar 智能会议室推荐功能正式推出

博客宣布 Google Calendar 推出基于 Google AI 的会议室自动推荐功能：根据参会者所在楼宇和楼层、历史预订、音视频设备需求和房间容量，在新的预订标签页中为每位参会者推荐可用会议室。前提是管理员已在 Calendar 中录入会议室的楼宇楼层信息并设置用户主要工作位置。管理员可通过 GCDS 或 Directory API 批量设置位置，也可让员工自行设置或由 Calendar 根据预订行为推断。

**阅读价值：**管理员可了解启用自动房间推荐的配置步骤（录入会议室信息、设置工作位置），会议组织者可为跨地点参会者自动预订会议室。功能面向所有 G Suite 版本，全量推出 1–3 天。

**证据与限制：**功能依赖管理员预先录入楼宇楼层信息和用户工作位置；推荐基于预订历史和行为推断，位置推断存在不确定性。

[原文](https://workspaceupdates.googleblog.com/2018/07/let-google-calendar-intelligently.html)
