---
article_id: c04842234e02bf2f6512
source_content_hash: 43b8a25b9b7e94b2090de43a559616dafa8198df97b53b7991b0d5ac133e3ff8
generated_at: '2026-11-16T11:44:59+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 43b8a25b9b7e94b2090d
source_anchor: you’ll see all Gmail log events from the Security Investigation Tool
  (SIT) in your Google Workspace logs and reports in BigQuery
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:59+00:00'
  source_content_hash: 43b8a25b9b7e94b2090de43a559616dafa8198df97b53b7991b0d5ac133e3ff8
  reading_scope: full_text
---

# 统一 Security Investigation Tool 与 BigQuery 的 Gmail 数据

Google Workspace 将 Security Investigation Tool 中的全部 Gmail 日志事件纳入 Google Workspace logs and reports in BigQuery，以统一审计数据入口。新增信息包括设备类型以及投递后的操作，例如打开、删除、点击链接和下载附件；公告称这能让管理员更完整地查看域内 Gmail 活动，并保持不同报告工具之间的一致性。

**阅读价值：**符合资格的管理员可在 BigQuery 中集中查询 Gmail 审计事件，结合设备和投递后操作分析域内活动，并按公告提供的 schema 使用新增列。

**证据与限制：**该更新遵循标准 BigQuery 定价；只面向 Enterprise Essentials、Enterprise Standard、Enterprise Plus、Education Plus 和 Education Standard，其他列出的版本不可用。公告描述的是日志覆盖和一致性改进，不是安全事件检测准确率提升。

[原文](https://workspaceupdates.googleblog.com/2023/05/update-gmail-data-security-investigation-tool-bigquery.html)
