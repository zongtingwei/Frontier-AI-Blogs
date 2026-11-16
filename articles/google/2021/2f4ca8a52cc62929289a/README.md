# Google Calendar API 查询配额改为按分钟管理

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-06-18

博客说明 Google Calendar API 的查询使用量从按日监控和限制改为按分钟监控和限制。超过配额时，请求会被限流，直到配额恢复，而不是导致当天剩余请求全部失败。官方建议使用推送通知、随机化请求时间、带同步令牌的增量同步、较大的分页大小、按变更更新事件，以及指数退避重试。

### 用途

开发者可据此调整同步和重试策略，降低突发请求造成的限流，并在 Google API Console 中查看使用量和配额。

### 证据与限制

这是博客对 2021 年配额行为的说明；具体配额数值未列出。建议是工程实践指导，不能保证任何特定应用达到某种吞吐量。

[原文](https://workspaceupdates.googleblog.com/2021/06/google-calendar-api-update.html)
