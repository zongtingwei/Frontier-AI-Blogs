# 数据区域扩大覆盖并支持按群组管理

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-02-06

博客介绍了 Data regions 的三项扩展：覆盖 Gmail 和 Calendar 用户索引、覆盖 Google Keep 静态主数据及备份，并允许按群组设置数据区域。数据区域报告面板移至 Admin Console > Reports > Data Regions；部署后相关 Keep 数据及 Gmail、Calendar 索引会按既有政策自动迁移。

### 用途

管理员可用群组而非仅组织单位配置数据区域，适合在不改变组织结构的情况下实施区域存储策略，并在新报告位置监控迁移进度。

### 证据与限制

功能仅适用于 G Suite Business、Enterprise 和 Enterprise for Education；Basic、G Suite for Education、Nonprofits 不可用。数据区域默认关闭，但已有政策可能触发自动迁移。

[原文](https://workspaceupdates.googleblog.com/2020/02/data-regions-improvements-indices-keep-groups.html)
