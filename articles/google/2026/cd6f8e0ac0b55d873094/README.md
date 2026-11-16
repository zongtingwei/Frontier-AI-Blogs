# Connected Sheets 以 BigQuery ML 和 TimesFM 检测时间序列异常

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-27

博客介绍 Connected Sheets 的时间序列异常检测，利用 BigQuery ML 与 TimesFM 对 BigQuery 数据进行零样本分析，无需手动训练模型或编写 SQL。用户可通过侧栏设置时段、输入筛选及默认0.95的异常概率阈值，结果提供 is_anomaly 标记与上下界列，便于排序和筛选。异常检测提取结果还可定时刷新，公告称该功能当时已推出。

### 用途

可供分析人员直接在 Sheets 中配置异常筛查、检查标记与区间，并安排定期刷新，建立持续观察时间序列变化的工作流程。

### 证据与限制

需拥有已启用计费的 BigQuery 项目权限；公告面向所有 Workspace 客户及个人 Google 账号用户，无管理员控制项。0.95 是默认阈值而非准确率，原文未提供检测基准、误报率或费用数据，异常标记也不能直接解释原因。

[原文](https://workspaceupdates.googleblog.com/2026/05/easily-identify-data-irregularities-with-anomaly-detection-in-Connected-Sheets.html)
