---
article_id: 34462e3db130956f4ffa
source_content_hash: 4010061d0cd81472d8caf2c97c0050010a7f7e93fa076094a8c6b334d9c5dab8
generated_at: '2026-11-16T12:51:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4010061d0cd81472d8ca
source_anchor: we’re removing some Drive metrics from the Admin console Reports API
  starting May 29th, 2018
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:51:51+00:00'
  source_content_hash: 4010061d0cd81472d8caf2c97c0050010a7f7e93fa076094a8c6b334d9c5dab8
  reading_scope: full_text
---

# Admin console Reports API 移除绝对指标

博客提醒：从 2018 年 5 月 29 日起，Admin console Reports API 将移除 Google Drive 的绝对计数指标，改用基于活动的指标。该变更此前已宣布，Admin console 界面也在 2017 年 10 月更新；旧指标此后不再通过 Reports API 提供。

**阅读价值：**使用 Drive 报表 API 的脚本和数据管道需要改用活动指标，并检查依赖旧绝对计数的报表或告警。

**证据与限制：**原文只说明移除时间和指标类型，没有列出具体字段、替代字段映射或迁移代码示例；内容是 2018 年的变更提醒。

[原文](https://workspaceupdates.googleblog.com/2018/05/reminder-absolute-metrics-removed-from.html)
