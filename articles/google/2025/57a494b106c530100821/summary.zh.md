---
article_id: 57a494b106c530100821
source_content_hash: 69f90a7092b6b9d4cb60cd23e7dc8d3717f0d598e429de229f974d6c99fcb09b
generated_at: '2026-11-16T11:33:56+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 69f90a7092b6b9d4cb60
source_anchor: This will allow users to provide partial OAuth consent when authorizing
  new applications built on these platforms.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:55+00:00'
  source_content_hash: 69f90a7092b6b9d4cb60cd23e7dc8d3717f0d598e429de229f974d6c99fcb09b
  reading_scope: full_text
---

# Apps Script 已发布网页应用与 Workspace 插件扩展细粒度 OAuth 授权

博客宣布，按权限范围分别授权的 OAuth 同意界面将扩展至 Apps Script 驱动的已发布网页应用和 Workspace 插件，包括以插件形式构建的 Chat 应用。用户可只批准部分权限；开发者可通过 ScriptApp 与 AuthorizationInfo 检查已获权限并在缺失时中止执行，计划自2026年1月7日起延长推出，可能超过15天。

**阅读价值：**为开发者适配部分授权提供具体接口与测试方向，帮助应用在权限不足时采取明确的保护措施。

**证据与限制：**新界面仅用于新的 OAuth 权限授予，也包括授权到期后的重新同意；已有授权不受影响。公告面向所有 Workspace 客户和 Individual 订阅者，无管理员开关，推出计划不代表已完成部署。

[原文](https://workspaceupdates.googleblog.com/2025/11/granular-oauth-consent-in-webapps.html)
