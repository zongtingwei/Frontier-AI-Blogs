# Connected Sheets 接入 BigQuery ML 与 TimesFM 数据预测

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-02-17

博客介绍，Connected Sheets 利用 BigQuery ML 和 TimesFM，让用户直接在 Sheets 中预测销售、需求等指标，无需编写 SQL、Python 或自行训练模型。用户可基于已有 BigQuery 数据集或自定义查询设置预测跨度和置信区间，按地区或产品等维度同时预测多条时间序列；单条序列会自动生成历史数据与预测对照图。

### 用途

为业务人员提供表格内的预测配置入口，可用于分地区、分产品的销售或需求规划参考。

### 证据与限制

官方称 TimesFM 预训练使用了数十亿真实数据点，但未提供该功能的准确率、对照评测或具体业务验证，预测不代表已发生的结果。当时宣布面向所有 Workspace 客户和个人 Google 账户用户，数据入口依赖 BigQuery 数据集或查询。

[原文](https://workspaceupdates.googleblog.com/2026/02/forecast-data-in-connected-sheets-BigQueryML-TimesFM.html)
