---
article_id: 39968e577fb7e2c7172c
source_content_hash: 056ea611c4b719daa78339b473b4fdf78d1953a28f3d9e8615622b574d1e4be8
generated_at: '2026-11-16T11:35:06+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 056ea611c4b719daa783
source_anchor: This will allow users of these add-on types to provide partial OAuth
  consent when authorizing new add-ons.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:04+00:00'
  source_content_hash: 056ea611c4b719daa78339b473b4fdf78d1953a28f3d9e8615622b574d1e4be8
  reading_scope: full_text
---

# 已发布的 Google 编辑器插件将支持逐项 OAuth 授权

博客介绍，细粒度 OAuth 同意界面将扩展至基于 Apps Script 的已发布编辑器插件，用户可仅批准部分权限，例如允许访问 Sheets 而不允许访问 Forms。开发者可借助 ScriptApp 和 AuthorizationInfo 检查已授予权限，并在权限不足时提前终止执行；最新更新将推出时间改为2025年12月第二周，可见时间可能超过15天。

**阅读价值：**用户可按实际用途选择授权范围；插件开发者可据此检查并测试部分授权情况下的执行逻辑，避免缺少必要权限时继续运行。

**证据与限制：**新界面仅用于新的 OAuth 权限授予，包括授权到期后的重新同意；既有授权不受影响。原文列明适用于全部 Google Workspace 客户及 Workspace Individual 订阅者，无管理员控制项；最新时间为计划，不能据此确认已完成上线。

[原文](https://workspaceupdates.googleblog.com/2025/08/granular-oauth-consent-in-google-apps.html)
