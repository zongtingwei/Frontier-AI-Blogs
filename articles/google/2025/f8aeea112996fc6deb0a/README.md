# Google Calendar 为次级日历引入专属所有者与转移机制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-11

博客介绍，Google Calendar 计划为每个次级日历指定唯一所有者：新日历由创建者拥有，已有日历按权限自动分配，并继承所有者的组织政策。用户与管理员可通过日历设置或管理控制台在同一组织内转移所有权；API 可读取所有者，仅所有者能删除日历，且其权限不可在持有所有权期间降级。原公告称默认启用且不可关闭，但2026年3月31日的更新提示具体细节与时间表已有后续调整。

### 用途

可用于理解日历责任归属、人员离职或转组时的交接流程，以及通过 API 查询所有权的管理思路。

### 证据与限制

原公告面向所有 Workspace 客户及个人账户，原定 Workspace 域从2025年12月3日起扩展推出，可能超过15天；所给文本未包含后续公告内容，不能据此确认更新后的规则或时间表。

[原文](https://workspaceupdates.googleblog.com/2025/11/secondary-calendar-management-with-dedicated-owners.html)
