# Google Workspace Policy API 正式发布并扩大安全设置审计范围

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-02-20

博客宣布 Policy API 从公开测试转为正式发布，超级管理员可通过程序读取 Workspace 服务级设置与规则，并新增对 Calendar、Gmail 和两步验证设置的审计支持。ScubaGoggles 已发布利用该 API 对照 CISA 安全配置基线评估租户配置的版本，开源管理工具 GAM 也已支持该接口。

### 用途

适合集中盘点安全配置、建立自动化基线检查流程，减少管理员在多个控制台页面之间逐项核查的操作。

### 证据与限制

当时面向所有 Google Workspace 客户，但使用者必须是超级管理员。通过 API 修改设置仍属于后续发布计划；配置基线对照不等于已证明系统安全，原文没有攻击防御效果评测。

[原文](https://workspaceupdates.googleblog.com/2025/02/policy-api-general-availability.html)
