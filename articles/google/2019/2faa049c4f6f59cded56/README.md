# 新增 G Suite OAuth API 活动审计报告

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-06-05

博客介绍 Reports API 和 Admin console 新增的 OAuth Token Audit Activity Events 中的“Activity”事件，用于显示二方和三方应用如何使用获授权的 G Suite OAuth API 令牌；同时，Authorize 和 Revoke 事件增加 Scope_data 参数，可按 OAuth 作用域和产品类别筛选。该事件在应用代表用户调用 Google Product API 时触发，多应用组织可能看到大量日志。

### 用途

管理员可通过 Activities.list()（applicationName=token）或 Admin console 的 Reports > Audit > Token 查看调用活动，识别应用使用的 API 方法并按授权范围筛查暴露情况。

### 证据与限制

功能仅面向特定 G Suite Enterprise、Enterprise for Education、Drive Enterprise 和 Cloud Identity Premium 版本；博客提示多应用组织的事件流量可能显著增加，但没有给出误报率、审计效果或风险下降数据。

[原文](https://workspaceupdates.googleblog.com/2019/06/new-g-suite-oauth-api-activity-reporting.html)
