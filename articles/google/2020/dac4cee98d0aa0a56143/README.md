# 应用访问控制新增阻止应用访问 G Suite 数据功能

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-07-21

博客介绍当时应用访问控制的改进：管理员现在可阻止应用访问任何 OAuth 2.0 scope，便于快速限制高风险或已失陷的应用。被阻止的应用将无法访问 Google 服务数据，无论其运行在 iOS、Android 还是网页端；用户尝试授权时会看到可自定义的错误信息。

### 用途

管理员可在 Admin 控制台的 Security > API controls > App access control 中使用该功能，快速封禁失陷应用保护数据，并结合信任、限制、阻止三种应用管理状态制定第三方应用策略。

### 证据与限制

该功能当时不适用于 G Suite Essentials 和 G Suite Enterprise Essentials 客户；博客发布于2020年7月，当前功能以官方文档为准。

[原文](https://workspaceupdates.googleblog.com/2020/07/block-apps-access-control-google-data.html)
