# Admin console Reports API 移除绝对指标

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-05-24

博客提醒：从 2018 年 5 月 29 日起，Admin console Reports API 将移除 Google Drive 的绝对计数指标，改用基于活动的指标。该变更此前已宣布，Admin console 界面也在 2017 年 10 月更新；旧指标此后不再通过 Reports API 提供。

### 用途

使用 Drive 报表 API 的脚本和数据管道需要改用活动指标，并检查依赖旧绝对计数的报表或告警。

### 证据与限制

原文只说明移除时间和指标类型，没有列出具体字段、替代字段映射或迁移代码示例；内容是 2018 年的变更提醒。

[原文](https://workspaceupdates.googleblog.com/2018/05/reminder-absolute-metrics-removed-from.html)
