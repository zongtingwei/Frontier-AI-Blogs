---
article_id: 34462e3db130956f4ffa
source_content_hash: 4010061d0cd81472d8caf2c97c0050010a7f7e93fa076094a8c6b334d9c5dab8
generated_at: '2026-12-17T05:36:34+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4010061d0cd81472d8ca
source_anchor: we’re removing absolute count metrics, which have been replaced by
  activity based metrics
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:33+00:00'
  source_content_hash: 4010061d0cd81472d8caf2c97c0050010a7f7e93fa076094a8c6b334d9c5dab8
  reading_scope: full_text
---

# Admin console Reports API 移除 Drive 绝对计数指标提醒

博客提醒，自2018年5月29日起，Admin console Reports API 将移除部分 Google Drive 绝对计数指标，这些指标已由基于活动的指标取代，届时旧指标无法再经该 API 获取。官方称此变更已提前一年公布，Admin console 用户界面也已于前一年10月更新。

**阅读价值：**可用于核对历史报表迁移节点，并提醒当时的管理员和开发者停止依赖旧绝对计数指标、改用活动指标。

**证据与限制：**仅为产品变更提醒，未逐项列出受影响指标、替代字段或代码迁移方法，不能据此判断当前 API 状态。

[原文](https://workspaceupdates.googleblog.com/2018/05/reminder-absolute-metrics-removed-from.html)
