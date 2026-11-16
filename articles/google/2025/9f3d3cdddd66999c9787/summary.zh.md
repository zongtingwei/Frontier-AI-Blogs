---
article_id: 9f3d3cdddd66999c9787
source_content_hash: 3a953000a9a466f977a99c5eb6a9c225ab88282a9282571572aaa253c4a2c92c
generated_at: '2026-11-16T11:37:14+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3a953000a9a466f977a9
source_anchor: Admins can export Gemini Audit logs to BigQuery Export for further
  analysis of user activity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:37:14+00:00'
  source_content_hash: 3a953000a9a466f977a99c5eb6a9c225ab88282a9282571572aaa253c4a2c92c
  reading_scope: full_text
---

# Gemini 审计日志支持导出至 BigQuery

博客宣布管理员当时可将 Gemini 审计日志导出至 BigQuery，进一步分析用户在 Workspace 各应用中与 Gemini 交互的活动。该能力补充了此前通过 Reporting API、安保调查工具和审计调查工具访问日志的方式，发布时已向符合资格的快速发布域和计划发布域开放，终端用户无需操作。

**阅读价值：**可将 Gemini 使用活动日志纳入 BigQuery 分析流程，为管理员调查和分析组织内使用情况提供数据入口。

**证据与限制：**适用版本限 Frontline Standard/Plus、Enterprise Standard/Plus、Education Standard/Plus 及 Enterprise Essentials Plus。原文未说明日志字段、保留期限、导出延迟或分析结果，不足以判断具体审计覆盖范围。

[原文](https://workspaceupdates.googleblog.com/2025/08/export-gemini-audit-logs-to-bigquery.html)
