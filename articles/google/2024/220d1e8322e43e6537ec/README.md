# Meet Hardware 日志接入安全调查工具和 BigQuery

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-08-12

博客介绍 Meet hardware 日志事件现在可在安全调查工具中查看历史记录并创建自定义提醒，也可从单个设备页面跳转查看。通过 BigQuery 集成，管理员能批量导入日志，构建整个设备群的历史视图，并按使用量、特定时间段故障等维度进行分析。

### 用途

适合对 Meet Hardware 设备群进行历史审计、异常提醒、故障定位和规模化使用分析，尤其可将设备日志纳入 BigQuery 查询流程。

### 证据与限制

需要有效的 Google Meet hardware license 和相应 Security Center 权限；安全调查工具与 BigQuery 日志报告支持的 Workspace 版本并不完全相同，且本文描述的是 2024 年 8 月起逐步发布的功能。

[原文](https://workspaceupdates.googleblog.com/2024/08/google-meet-hardware-logs-security-investigation-tool-big-query.html)
