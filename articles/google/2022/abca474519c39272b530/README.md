# 将日志数据近实时导出到 BigQuery

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-05-18

此前 Google Workspace 日志导出采用每日同步，数据可能滞后三天；该更新将导出数据流缩短到十分钟以内。启用服务日志导出到 BigQuery 后无需额外管理员控制，适用范围限于指定的 Enterprise 和 Education 版本。

### 用途

适合更及时地进行安全威胁监测、活动分析和自定义报告。

### 证据与限制

博客使用“十分钟以内”的近实时目标，并非即时传输；功能不适用于列出的 Essentials、Business、部分 Enterprise、部分 Education、Frontline、Nonprofits、旧版 G Suite 及个人账户。

[原文](https://workspaceupdates.googleblog.com/2022/05/export-near-real-time-log-data-for-bigquery.html)
