---
article_id: abca474519c39272b530
source_content_hash: 7ddb4371b70a1bd402e7ab1618bfbcbfe4f4c89735f7dbea58a772deee4a0ae4
generated_at: '2026-11-16T12:45:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 7ddb4371b70a1bd402e7
source_anchor: exported log data streams will be near-real time (under 10 minutes)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:33+00:00'
  source_content_hash: 7ddb4371b70a1bd402e7ab1618bfbcbfe4f4c89735f7dbea58a772deee4a0ae4
  reading_scope: full_text
---

# 将日志数据近实时导出到 BigQuery

此前 Google Workspace 日志导出采用每日同步，数据可能滞后三天；该更新将导出数据流缩短到十分钟以内。启用服务日志导出到 BigQuery 后无需额外管理员控制，适用范围限于指定的 Enterprise 和 Education 版本。

**阅读价值：**适合更及时地进行安全威胁监测、活动分析和自定义报告。

**证据与限制：**博客使用“十分钟以内”的近实时目标，并非即时传输；功能不适用于列出的 Essentials、Business、部分 Enterprise、部分 Education、Frontline、Nonprofits、旧版 G Suite 及个人账户。

[原文](https://workspaceupdates.googleblog.com/2022/05/export-near-real-time-log-data-for-bigquery.html)
