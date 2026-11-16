# Admin 控制台新增终端用户 SAML 事件审计

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-06-27

博客介绍 Google Apps for Work 作为基于 SAML 2.0 的身份提供商，此前管理控制台只能追踪管理员对 SAML 应用的创建、修改和部署；此次新增终端用户事件审计，包括 SAML 登录成功和失败记录，位于 Reports > Audit > SAML。审计记录包含错误类型信息，并提供 OU 级过滤器以增强搜索。该功能为逐步推出，功能可见时间可能超过3天。

### 用途

管理员可利用 SAML 审计日志调试 SSO 运行时错误并监控用户登录事件，通过 OU 过滤器缩小搜索范围。

### 证据与限制

仅影响管理员；属于2016年公告的控制台功能，SAML 本身是身份验证与授权数据交换标准，不涉及认证方式本身的改变。

[原文](https://workspaceupdates.googleblog.com/2016/06/audit-end-user-saml-events-in-admin.html)
