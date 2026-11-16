# 为 API 驱动的 Drive 下载操作新增审计日志

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-05-28

博客介绍将由 Google Workspace API 触发的 Drive 文件下载记录加入 security investigation tool 和 audit and investigation tool。此前这类下载活动不会作为 Drive 日志事件显示，新增记录扩大了管理员识别和处理安全、隐私问题的能力。

### 用途

管理员可在相关调查工具中检索 API 驱动的下载事件，追踪用户活动并开展安全或隐私事件分诊。功能默认开启，无需配置。

### 证据与限制

可搜索范围取决于 Workspace 版本、管理员权限和数据源；原文说明可对所有用户执行搜索，但未改变其他访问限制。

[原文](https://workspaceupdates.googleblog.com/2024/05/audit-logs-for-API-based-actions.html)
