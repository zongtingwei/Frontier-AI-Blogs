# Calendar API v3 默认配额提高十倍

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2014.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2014-12-04

官方报告称 Calendar API v3 默认配额提高十倍，达到每天 100 万次请求，使应用无需申请额外配额即可支持约十倍用户量。若需要更多免费配额，可在开发者控制台申请；报告还建议使用推送通知、增量同步、较大分页、指数退避等方式高效使用配额。

### 用途

适用于扩大日历集成的请求容量，并通过事件推送和增量同步减少不必要的轮询与重复读取。

### 证据与限制

100 万次是报告所述默认每日配额；更高配额需申请，实际容量仍受配额审批和调用方式影响。

[原文](https://workspaceupdates.googleblog.com/2014/12/quota-for-calendar-api-v3-now-10-times.html)
