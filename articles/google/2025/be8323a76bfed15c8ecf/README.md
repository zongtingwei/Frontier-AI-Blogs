# Apps Script IDE 引入细粒度 OAuth 同意

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-01-08

Google Apps Script 的 OAuth 同意界面现在允许用户仅授权请求范围中的部分 OAuth scopes。例如脚本同时请求 Sheets 和 Forms 文件访问时，用户可以只允许 Sheets。ScriptApp 和 AuthorizationInfo 新增方法，供开发者读取脚本已获授权的 scopes；未授权部分、脚本新增 scopes 或权限被撤销时，系统可能再次请求同意。

### 用途

适合需要降低第三方脚本数据访问范围的用户和开发者，也便于程序检查当前授权状态并处理缺失权限。

### 证据与限制

该功能仅适用于已迁移到 V8 runtime 的脚本，且当前首先用于 Apps Script IDE 执行；既有授权不受影响，其他执行场景将后续推出。

[原文](https://workspaceupdates.googleblog.com/2025/01/granular-oauth-consent-in-google-apps-script.html)
