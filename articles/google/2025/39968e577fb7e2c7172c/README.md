# 已发布的 Google 编辑器插件将支持逐项 OAuth 授权

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-11

博客介绍，细粒度 OAuth 同意界面将扩展至基于 Apps Script 的已发布编辑器插件，用户可仅批准部分权限，例如允许访问 Sheets 而不允许访问 Forms。开发者可借助 ScriptApp 和 AuthorizationInfo 检查已授予权限，并在权限不足时提前终止执行；最新更新将推出时间改为2025年12月第二周，可见时间可能超过15天。

### 用途

用户可按实际用途选择授权范围；插件开发者可据此检查并测试部分授权情况下的执行逻辑，避免缺少必要权限时继续运行。

### 证据与限制

新界面仅用于新的 OAuth 权限授予，包括授权到期后的重新同意；既有授权不受影响。原文列明适用于全部 Google Workspace 客户及 Workspace Individual 订阅者，无管理员控制项；最新时间为计划，不能据此确认已完成上线。

[原文](https://workspaceupdates.googleblog.com/2025/08/granular-oauth-consent-in-google-apps.html)
