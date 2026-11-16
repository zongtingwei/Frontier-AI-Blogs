# Google Chat 将细粒度 OAuth 授权扩展至各类 Apps Script 应用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-21

博客宣布，自2026年1月20日起，细粒度 OAuth 同意界面扩展至所有使用 Apps Script 的 Chat 应用，不再仅限于 Workspace 插件，逐步推出最多需15天。应用访问用户数据或代用户操作时需要 OAuth 授权，新界面允许用户选择应用可访问的具体数据；开发者需参考文档处理细粒度授权。

### 用途

可用于检查 Chat 应用如何处理用户选择性授权，并据此调整授权流程及相关开发实现。

### 证据与限制

新界面仅用于新增 OAuth 权限范围授权，既有授权不受影响，已授权应用的用户无需操作；该功能没有管理员控制项。

[原文](https://workspaceupdates.googleblog.com/2026/01/granular-oauth-consent-google-chat-apps.html)
