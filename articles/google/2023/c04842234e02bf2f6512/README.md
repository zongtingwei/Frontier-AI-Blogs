# 统一 Security Investigation Tool 与 BigQuery 的 Gmail 数据

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-05-26

Google Workspace 将 Security Investigation Tool 中的全部 Gmail 日志事件纳入 Google Workspace logs and reports in BigQuery，以统一审计数据入口。新增信息包括设备类型以及投递后的操作，例如打开、删除、点击链接和下载附件；公告称这能让管理员更完整地查看域内 Gmail 活动，并保持不同报告工具之间的一致性。

### 用途

符合资格的管理员可在 BigQuery 中集中查询 Gmail 审计事件，结合设备和投递后操作分析域内活动，并按公告提供的 schema 使用新增列。

### 证据与限制

该更新遵循标准 BigQuery 定价；只面向 Enterprise Essentials、Enterprise Standard、Enterprise Plus、Education Plus 和 Education Standard，其他列出的版本不可用。公告描述的是日志覆盖和一致性改进，不是安全事件检测准确率提升。

[原文](https://workspaceupdates.googleblog.com/2023/05/update-gmail-data-security-investigation-tool-bigquery.html)
