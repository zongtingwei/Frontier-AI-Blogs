# BigQuery 中 Gmail 日志迁移至统一 Workspace 日志

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-08-10

博客说明，已启用 BigQuery Export 的现有 Google Workspace 客户，其 Gmail 日志将迁移到 Google Workspace logs and reports in BigQuery；新客户将按新流程设置 Workspace BigQuery 项目。迁移期间，Gmail 数据会短期同时导出到旧的 Gmail-only 项目和新的或现有 Workspace 项目。合并后，管理员将在统一位置访问 Workspace 审计事件，且不能再通过管理控制台使用 Gmail logs in BigQuery。

### 用途

可帮助管理员把 Gmail 审计数据纳入统一日志空间，并据此迁移现有查询、视图和脚本。

### 证据与限制

双重导出会影响 BigQuery 配额、刷新频率和日志导出成本；博客强烈建议关闭旧 Gmail-only 项目的导出。该功能只适用于列明的 Enterprise 和 Education 版本，不适用于其他列出的版本及旧版 G Suite Basic 和 Business。

[原文](https://workspaceupdates.googleblog.com/2022/08/unified-experience-for-workspace-logs-in-bigquery.html)
