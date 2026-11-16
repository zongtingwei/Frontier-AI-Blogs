# 非 Google Calendar 用户将始终通过邮件收到日历更新

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-10-02

博客宣布 Google Calendar 更改对不使用 Google Calendar 的与会者的通知方式：事件创建、更新或删除时，这类用户将始终收到邮件通知，因为部分日历系统此前不会在无邮件情况下更新信息，导致事件信息过时。创建或更改事件时的"不发送通知"选项仅适用于 Google Calendar 用户，其日历无论如何都会保持同步；Calendar API 也新增 sendUpdates 参数支持此功能。

### 用途

帮助组织了解跨日历系统协作时事件更新的送达机制变化，开发者可参考 sendUpdates 参数文档。

### 证据与限制

描述2018年行为，适用于 G Suite 各版本；Scheduled Release 晚于 Rapid Release 两周推出。

[原文](https://workspaceupdates.googleblog.com/2018/10/non-google-calendar-users-receive-email-updates.html)
