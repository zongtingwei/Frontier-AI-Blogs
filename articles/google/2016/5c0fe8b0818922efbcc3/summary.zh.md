---
article_id: 5c0fe8b0818922efbcc3
source_content_hash: c955ec96e54e760e078006aa9a6d716011eb040e6a96d99839e081541433af78
generated_at: '2026-11-16T12:44:47+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c955ec96e54e760e0780
source_anchor: adding new Hangouts metrics to the [Reports API]
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:46+00:00'
  source_content_hash: c955ec96e54e760e078006aa9a6d716011eb040e6a96d99839e081541433af78
  reading_scope: full_text
---

# Reports API 新增 Hangouts 指标并调整 Google+ 活跃指标

博客介绍 Google 在 Admin SDK 的 Reports API 中新增 Hangouts 指标，可按平台（Android、iOS、网页、cfm）追踪视频通话次数、总通话分钟数和视频会议数，如 gplus.num_video_calls_android 等。同时，由于 Hangouts、YouTube 评论、Photos 等 Google+ 组件被拆分出核心产品，Google+ 活跃用户指标（1/7/30天活跃用户）改为仅反映 Google+ 本身的用户，管理员会看到数值变化。

**阅读价值：**帮助管理员和开发者理解新增的 Hangouts 视频通话指标名称与用途，以及 Google+ 活跃用户数下降的原因，避免误读报告数据。

**证据与限制：**为2016年官方更新公告，描述当时的指标定义；Google+ 活跃指标数值变化源于产品拆分而非使用量下降。

[原文](https://workspaceupdates.googleblog.com/2016/08/new-metrics-on-hangouts-and-changes-to.html)
