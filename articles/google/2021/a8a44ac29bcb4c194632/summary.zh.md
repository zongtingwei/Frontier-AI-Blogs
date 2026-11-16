---
article_id: a8a44ac29bcb4c194632
source_content_hash: b469826d553a16cdf8119ed22800f772c2baf88414287c410a8db26e9d9aacc2
generated_at: '2026-11-16T12:44:30+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b469826d553a16cdf811
source_anchor: We’re making two enhancements for Google Classroom, which will help
  Google Workspace
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:29+00:00'
  source_content_hash: b469826d553a16cdf8119ed22800f772c2baf88414287c410a8db26e9d9aacc2
  reading_scope: full_text
---

# Google Classroom 新增审计日志和 BigQuery 活动日志

博客介绍了两项面向 Google Workspace for Education 管理员的 Classroom 使用分析功能：Admin console 中的 Classroom 审计日志，以及 BigQuery 中的 Classroom 活动日志和 Data Studio 仪表板。审计日志可帮助定位谁移除了学生、谁在特定日期归档了课程等操作；符合条件的 Education Standard 和 Education Plus 客户可将数据导出到 BigQuery，并基于模板查询和定制报表。

**阅读价值：**可用于追踪 Classroom 管理操作、查询组织内活动，并通过 BigQuery 和 Data Studio 制作定制分析视图。

**证据与限制：**审计日志和 BigQuery/Data Studio 的可用版本范围不同，后者仅面向 Education Standard 和 Education Plus；终端用户无需操作，文章未说明日志保留期或数据延迟。

[原文](https://workspaceupdates.googleblog.com/2021/09/google-classroom-activity-audit-logs-and-big-query-activity-logs.html)
