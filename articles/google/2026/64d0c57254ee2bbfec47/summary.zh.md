---
article_id: 64d0c57254ee2bbfec47
source_content_hash: 020fef32b498fd3368d0e0a43b73fe305d002aa0fab1dd877926543537ba2b3c
generated_at: '2026-12-19T06:29:36+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 020fef32b498fd3368d0
source_anchor: Connected Sheets now reuses running and recently completed BigQuery
  queries
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:36+00:00'
  source_content_hash: 020fef32b498fd3368d0e0a43b73fe305d002aa0fab1dd877926543537ba2b3c
  reading_scope: full_text
---

# Connected Sheets 改进复杂 BigQuery 查询刷新

Connected Sheets 当时开始跨手动和计划刷新复用正在运行或近期完成的 BigQuery 查询。手动查询超过30分钟时，Sheets 的超时提示新增 Check status，可重新连接原任务并在完成后加载结果，而非从头重复查询；计划刷新超时后，24小时内的下一次运行会自动采用已完成结果。新计划刷新默认启用查询复用，无管理员开关，2026年12月15日起渐进推出。

**阅读价值：**可减少大型数据集和复杂查询刷新时的重复任务，并给出计划刷新的具体设置入口。

**证据与限制：**计划刷新复用受24小时窗口限制；公告未提供查询耗时或成本改善的实测数据，且仅适用于能在 Connected Sheets 使用 BigQuery 的 Workspace 客户。

[原文](https://workspaceupdates.googleblog.com/2026/12/more-reliable-refreshes-for-complex-BigQuery-queries-in-Connected-Sheets.html)
