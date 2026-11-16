# HTTP 版 Google Workspace 插件支持逐项 OAuth 授权

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-06

博客介绍基于 HTTP 端点的 Workspace 插件采用细粒度 OAuth 同意界面，用户可逐项授予权限范围，按实际使用的应用授权；调用未授权功能、增加权限或撤销访问后，插件可能再次请求同意。公告规定2025年5月27日之后新建的插件必须支持，现有插件须在12月1日前适配；推送从5月6日开始，预计5月31日完成。

### 用途

为插件开发者安排权限适配提供时间表，并帮助设计部分授权下的功能访问和后续补充授权流程。

### 证据与限制

当时不适用于管理员首次安装、通过管理控制台更新插件权限或以 Apps Script 构建的 Workspace 插件。新界面仅用于新增 OAuth 授权，已有授权不受影响；管理员控制项未变更。

[原文](https://workspaceupdates.googleblog.com/2025/05/granular-oauth-consent-in-http-google-workspace-add-ons.html)
