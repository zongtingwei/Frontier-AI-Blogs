---
article_id: c465afed73b9cdd7ed13
source_content_hash: bc0aa02750661a6edfe3946eeb40421cf53c54da60a0402f6baadbf364105ae7
generated_at: '2026-11-16T12:52:47+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: bc0aa02750661a6edfe3
source_anchor: we'll now pull data from one centralized, reliable source
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:52:47+00:00'
  source_content_hash: bc0aa02750661a6edfe3946eeb40421cf53c54da60a0402f6baadbf364105ae7
  reading_scope: full_text
---

# 管理控制台改进 G Suite 活跃用户指标计算

博客介绍 G Suite 改变了 Gmail、Calendar、Hangouts Chat 和 Hangouts Meet 活跃用户指标的计算方式：此前数据来自多个来源，导致 Work Insights 与管理控制台报告之间出现不一致；此后改为从基于用户直接交互日志的单一集中来源拉取数据。管理员可在管理控制台 Reports 中按 1 天、7 天或 30 天筛选应用使用情况。

**阅读价值：**管理员可据此获得更准确一致的应用使用数据，用于分析域名内的应用使用和组织需求；更新后的指标同样出现在 Admin SDK Reports API 和 BigQuery 导出中，可供开发人员集成。

**证据与限制：**仅面向管理员，最终用户无需操作；描述基于 2019 年 6 月的官方博客，涉及的具体产品名称（如 Hangouts Chat/Meet）为当时名称。

[原文](https://workspaceupdates.googleblog.com/2019/06/updated-active-user-metrics.html)
