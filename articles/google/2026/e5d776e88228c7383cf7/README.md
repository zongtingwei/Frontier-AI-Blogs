# Google Sheets 新增股票图表类型用于价格走势可视化

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-05

博客介绍 Google Sheets 新增股票图表支持，将每个时间段的多个价格点压缩为单一标记，便于直观查看证券完整交易区间。用户可创建并自定义 High-Low-Close（HLC）和 Open-High-Low-Close（OHLC）两种图表类型。同时提升了 Excel 导入兼容性：此前含股票图表的 Excel 文件导入 Sheets 时图表会被完全丢弃，现在 HLC 和 OHLC 图表在 Excel 与 Sheets 之间转换时可被准确保留。

### 用途

金融分析师可在 Sheets 中跟踪股票和商品、基于历史价格数据构建估值模型，并避免从 Excel 导入后手动重建图表。

### 证据与限制

功能无管理员和用户设置开关。按官方报告，Rapid Release 域自2026年10月5日起逐步推出，Scheduled Release 域自2026年10月22日起推出（各最长15天），面向所有 Workspace 客户及个人 Google 账户用户。

[原文](https://workspaceupdates.googleblog.com/2026/10/use-stock-charts-in-sheets-to-better-visualize-price-movements.html)
