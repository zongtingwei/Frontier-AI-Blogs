---
article_id: f1b9ede14b60f07469f8
source_content_hash: 21a209b0e13b43942559e84d717eb5b26a2a5d10dd3b7d4f9e10b09d23f85fce
generated_at: '2026-11-16T12:44:38+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 21a209b0e13b43942559
source_anchor: This change will only impact existing Google Workspace customers, who
  have BigQuery Export enabled
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:38+00:00'
  source_content_hash: 21a209b0e13b43942559e84d717eb5b26a2a5d10dd3b7d4f9e10b09d23f85fce
  reading_scope: full_text
---

# BigQuery 中 Gmail 日志迁移至统一 Workspace 日志

博客说明，已启用 BigQuery Export 的现有 Google Workspace 客户，其 Gmail 日志将迁移到 Google Workspace logs and reports in BigQuery；新客户将按新流程设置 Workspace BigQuery 项目。迁移期间，Gmail 数据会短期同时导出到旧的 Gmail-only 项目和新的或现有 Workspace 项目。合并后，管理员将在统一位置访问 Workspace 审计事件，且不能再通过管理控制台使用 Gmail logs in BigQuery。

**阅读价值：**可帮助管理员把 Gmail 审计数据纳入统一日志空间，并据此迁移现有查询、视图和脚本。

**证据与限制：**双重导出会影响 BigQuery 配额、刷新频率和日志导出成本；博客强烈建议关闭旧 Gmail-only 项目的导出。该功能只适用于列明的 Enterprise 和 Education 版本，不适用于其他列出的版本及旧版 G Suite Basic 和 Business。

[原文](https://workspaceupdates.googleblog.com/2022/08/unified-experience-for-workspace-logs-in-bigquery.html)
