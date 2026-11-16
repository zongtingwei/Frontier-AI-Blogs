# Google Calendar 支持付费预约

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-07-10

Google Calendar 将付费预约整合到预约日程中，预约提供者可连接 Stripe 并设定价格，预约者在预订页面选择时间并输入信用卡信息。Calendar 会将用户重定向到 Stripe，不处理或存储支付信息，也不收取平台费用；取消和退款由提供者和预约者通过 Stripe 控制面板处理。该功能面向多个 Workspace 版本及 Workspace Individual，管理员默认设置因版本而异。

### 用途

提供咨询、课程或其他预约服务的用户可在预约时收取预付款，利用 Stripe 处理支付，并在 Calendar 中管理预约时间与付款设置。

### 证据与限制

Google 不处理或存储信用卡等支付信息，也不能协助支付或退款问题；取消和退款需由双方在 Stripe 控制面板完成。Business Standard 默认开启，其他版本通常需管理员启用，且发布按域分阶段进行。

[原文](https://workspaceupdates.googleblog.com/2023/07/paid-appointment-bookings-in-google-calendar.html)
