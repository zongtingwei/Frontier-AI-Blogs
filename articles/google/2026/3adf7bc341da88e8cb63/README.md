# Google Sheets 改进 Excel 文件导入：表格与关联数据透视表

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-11

博客介绍 Google Sheets 在从 Microsoft Excel 导入文件时的两项改进：Excel 表格现在可直接导入为 Sheets 表格；同时完整支持导入基于表格范围的 Excel 数据透视表。此前 Excel 表格不会转为 Sheets 表格，关联表格的数据透视表会被替换为静态网格；新改进使导入后数据结构和格式保持完好，无需手动重建即可直接使用。

### 用途

从 Excel 迁移到 Sheets 的用户可保留表格结构和格式，避免透视表变为静态数据后需手工重建，节省转换工作量。

### 证据与限制

表格导入已在 Rapid 与 Scheduled Release 域开放；关联数据透视表导入自 2026 年 8 月 11 日起渐进式推出（最长 15 天可见）；两项功能无管理员控制；面向所有 Google Workspace 客户及个人账户用户。

[原文](https://workspaceupdates.googleblog.com/2026/08/improved-file-import-google-sheets-tables.html)
