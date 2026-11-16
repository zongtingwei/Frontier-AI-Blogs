# Apps Script 已发布网页应用与 Workspace 插件扩展细粒度 OAuth 授权

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-24

博客宣布，按权限范围分别授权的 OAuth 同意界面将扩展至 Apps Script 驱动的已发布网页应用和 Workspace 插件，包括以插件形式构建的 Chat 应用。用户可只批准部分权限；开发者可通过 ScriptApp 与 AuthorizationInfo 检查已获权限并在缺失时中止执行，计划自2026年1月7日起延长推出，可能超过15天。

### 用途

为开发者适配部分授权提供具体接口与测试方向，帮助应用在权限不足时采取明确的保护措施。

### 证据与限制

新界面仅用于新的 OAuth 权限授予，也包括授权到期后的重新同意；已有授权不受影响。公告面向所有 Workspace 客户和 Individual 订阅者，无管理员开关，推出计划不代表已完成部署。

[原文](https://workspaceupdates.googleblog.com/2025/11/granular-oauth-consent-in-webapps.html)
