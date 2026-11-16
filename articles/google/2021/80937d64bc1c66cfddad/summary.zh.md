---
article_id: 80937d64bc1c66cfddad
source_content_hash: 80073486857b6edade19f756d32c188afffd82e701002f655795029996ea2d35
generated_at: '2026-11-16T11:52:55+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 80073486857b6edade19
source_anchor: 'Hourly refreshes

  - Specific start dates

  - Frequency options such as every five days'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:54+00:00'
  source_content_hash: 80073486857b6edade19f756d32c188afffd82e701002f655795029996ea2d35
  reading_scope: full_text
---

# Connected Sheets 定时刷新改进正式发布

博客介绍 Connected Sheets 定时刷新的三项改进正式可用：支持每小时刷新、可指定刷新开始日期、以及每五天或每两月等频率选项。功能默认开启，但组织需先配置 BigQuery，且用户需有 BigQuery 表或视图的访问权限。

**阅读价值：**需要定时自动刷新 BigQuery 数据的分析人员可利用更细粒度的调度选项，灵活安排 Sheets 中数据的刷新频率和起始时间。

**证据与限制：**仅面向 Enterprise Essentials、Enterprise Standard、Enterprise Plus、Education Plus 和 Education Standard 客户，不适用于 Essentials、Business 系列及 G Suite Basic/Business 等版本。

[原文](https://workspaceupdates.googleblog.com/2021/07/scheduled-refresh-improvements-for-connected-sheets.html)
