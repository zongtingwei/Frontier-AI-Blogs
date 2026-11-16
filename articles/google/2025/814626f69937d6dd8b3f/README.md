# 管理控制台新增数据迁移日志事件

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-17

博客宣布，新数据迁移服务的日志事件可在审计与调查工具及安全调查工具中查看，管理员可搜索迁移发起人、数据类型、设置或执行时间，并了解迁移进度。具备安全调查工具权限的客户还能查看迁移对象详情、排查问题和创建自定义规则；部分版本支持导出至 BigQuery，相关导出功能自2025年6月17日起逐步推出，最长15天可见。

### 用途

管理员可用这些日志追踪迁移责任与进度、定位异常，并在具备资格时通过 BigQuery 制作进一步分析和自定义报告。

### 证据与限制

审计与调查工具面向所有 Workspace 客户，安全调查工具与 BigQuery 导出仅覆盖列明版本，且两者范围不同；Cloud Identity Premium 被列入安全调查工具范围，但未列入导出范围。终端用户无需操作。

[原文](https://workspaceupdates.googleblog.com/2025/06/data-migration-log-events-admin-console.html)
