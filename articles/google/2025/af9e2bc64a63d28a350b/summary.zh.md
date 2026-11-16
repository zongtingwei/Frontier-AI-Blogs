---
article_id: af9e2bc64a63d28a350b
source_content_hash: 5b9795d77361442f96fb4af90bb4160b303c73eb5163f95c533443026b8d85ae
generated_at: '2026-11-16T11:34:26+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 5b9795d77361442f96fb
source_anchor: This new connectivity expedites the analysis workflow by allowing users
  to directly ingest large datasets
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:25+00:00'
  source_content_hash: 5b9795d77361442f96fb4af90bb4160b303c73eb5163f95c533443026b8d85ae
  reading_scope: full_text
---

# Google Sheets 新增大型 CSV 直传 BigQuery 分析入口

博客介绍，用户从 Drive 打开大型 CSV，或通过 Sheets 的“数据 > 数据连接器”菜单，可将数据直接导入 BigQuery，再通过 Connected Sheets 使用图表、数据透视表和公式分析整个数据集。该入口旨在减少此前准备数据所需的独立管道、处理工具或多次上传步骤，默认向具备 BigQuery 表写入权限的用户开放。快速发布域和计划发布域分别从2025年11月3日、18日起逐步推出，均最长15天可见。

**阅读价值：**适合规划超过 Sheets 原生上传能力的 CSV 分析流程，将数据导入与表格分析衔接起来，并提前检查 BigQuery 写入权限。

**证据与限制：**公告覆盖所有 Workspace 客户、Workspace Individual 订阅者及个人 Google 账户，但使用仍受写入权限约束；“任意规模”是原文描述，未提供容量、费用或性能测试数据。

[原文](https://workspaceupdates.googleblog.com/2025/11/analyze-large-scale-csv-files-in-google-sheets.html)
