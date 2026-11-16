# Workspace Policy API 为 DLP 增加策略修改端点

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-08

博客介绍，Workspace Policy API 在既有 Get、List 只读能力之外，为数据丢失防护（DLP）规则和检测器增加 Create、Update、Delete 端点，使超级管理员可编程管理策略从创建到实时启停的生命周期。这次发布将管理控制台已有能力开放给 API；文中同时说明 DLP 可针对 Drive、Gmail、Chat 和 Chrome 内容设置规则，在发现违规时触发告警或阻止等保护操作。

### 用途

为批量创建、调整和删除 DLP 策略提供自动化入口；管理员也可参考公告所述的 GAM 支持，将策略管理纳入现有工具流程。

### 证据与限制

调用要求超级管理员权限，属于仅管理员使用的 API 更新，并非新增检测能力或防泄漏效果验证。公告当时列明面向所有 Workspace 客户及 Workspace Individual 订阅者，但正文未详列各服务的 DLP 授权条件。

[原文](https://workspaceupdates.googleblog.com/2026/06/introducing-workspace-policy-api-mutate-endpoints-for-DLP.html)
