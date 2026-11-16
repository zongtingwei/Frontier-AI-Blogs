# 管理控制台改进 G Suite 活跃用户指标计算

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-06-05

博客介绍 G Suite 改变了 Gmail、Calendar、Hangouts Chat 和 Hangouts Meet 活跃用户指标的计算方式：此前数据来自多个来源，导致 Work Insights 与管理控制台报告之间出现不一致；此后改为从基于用户直接交互日志的单一集中来源拉取数据。管理员可在管理控制台 Reports 中按 1 天、7 天或 30 天筛选应用使用情况。

### 用途

管理员可据此获得更准确一致的应用使用数据，用于分析域名内的应用使用和组织需求；更新后的指标同样出现在 Admin SDK Reports API 和 BigQuery 导出中，可供开发人员集成。

### 证据与限制

仅面向管理员，最终用户无需操作；描述基于 2019 年 6 月的官方博客，涉及的具体产品名称（如 Hangouts Chat/Meet）为当时名称。

[原文](https://workspaceupdates.googleblog.com/2019/06/updated-active-user-metrics.html)
