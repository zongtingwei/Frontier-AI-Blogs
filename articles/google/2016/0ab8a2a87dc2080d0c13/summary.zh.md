---
article_id: 0ab8a2a87dc2080d0c13
source_content_hash: 8c05b73e5013303459559e7cd676703d0de9478de223bb74377cd98bbd67de42
generated_at: '2026-11-16T12:44:03+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8c05b73e501330345955
source_anchor: Query files directly from Google Drive, without first loading them
  into BigQuery
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:03+00:00'
  source_content_hash: 8c05b73e5013303459559e7cd676703d0de9478de223bb74377cd98bbd67de42
  reading_scope: full_text
---

# Google BigQuery 与 Google Drive 集成

博客介绍 BigQuery（无服务器分析数据仓库，可用 SQL 分析大量数据）与 Google Drive 的集成，当时新增三项能力：从 BigQuery 界面将查询结果直接保存到 Google Sheets；无需先将文件加载进 BigQuery 即可直接查询 Drive 中的文件；以及可查询正在 Sheets 中编辑的电子表格。

**阅读价值：**数据分析人员可据此省去导出和加载步骤，直接查询 Drive 文件和 Sheets 表格，或将 BigQuery 查询结果存为 Sheets 供协作使用。

**证据与限制：**为 2016 年 5 月发布公告，反映当时功能；详细实现细节需参考文中链接的 Google Cloud Big Data 与 Machine Learning 博客原文。

[原文](https://workspaceupdates.googleblog.com/2016/05/google-bigquery-integrates-with-google.html)
