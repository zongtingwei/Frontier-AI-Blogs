---
article_id: 814626f69937d6dd8b3f
source_content_hash: 82c56b04351591b479803d6370d1a7af0c83c0f93ad95ca64c740743daf827ef
generated_at: '2026-11-16T11:35:18+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 82c56b04351591b47980
source_anchor: you can now access log events for the new data migration service in
  the audit and investigation tool
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:18+00:00'
  source_content_hash: 82c56b04351591b479803d6370d1a7af0c83c0f93ad95ca64c740743daf827ef
  reading_scope: full_text
---

# 管理控制台新增数据迁移日志事件

博客宣布，新数据迁移服务的日志事件可在审计与调查工具及安全调查工具中查看，管理员可搜索迁移发起人、数据类型、设置或执行时间，并了解迁移进度。具备安全调查工具权限的客户还能查看迁移对象详情、排查问题和创建自定义规则；部分版本支持导出至 BigQuery，相关导出功能自2025年6月17日起逐步推出，最长15天可见。

**阅读价值：**管理员可用这些日志追踪迁移责任与进度、定位异常，并在具备资格时通过 BigQuery 制作进一步分析和自定义报告。

**证据与限制：**审计与调查工具面向所有 Workspace 客户，安全调查工具与 BigQuery 导出仅覆盖列明版本，且两者范围不同；Cloud Identity Premium 被列入安全调查工具范围，但未列入导出范围。终端用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2025/06/data-migration-log-events-admin-console.html)
