---
article_id: be8323a76bfed15c8ecf
source_content_hash: b6166d10a573df3a58e881a2d6db8f126c17cb5069b415ec714265ea0178d9d1
generated_at: '2026-11-16T11:39:07+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b6166d10a573df3a58e8
source_anchor: Starting today, the OAuth consent screen will now let users specify
  which individual OAuth scopes they would like to authorize
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:06+00:00'
  source_content_hash: b6166d10a573df3a58e881a2d6db8f126c17cb5069b415ec714265ea0178d9d1
  reading_scope: full_text
---

# Apps Script IDE 引入细粒度 OAuth 同意

Google Apps Script 的 OAuth 同意界面现在允许用户仅授权请求范围中的部分 OAuth scopes。例如脚本同时请求 Sheets 和 Forms 文件访问时，用户可以只允许 Sheets。ScriptApp 和 AuthorizationInfo 新增方法，供开发者读取脚本已获授权的 scopes；未授权部分、脚本新增 scopes 或权限被撤销时，系统可能再次请求同意。

**阅读价值：**适合需要降低第三方脚本数据访问范围的用户和开发者，也便于程序检查当前授权状态并处理缺失权限。

**证据与限制：**该功能仅适用于已迁移到 V8 runtime 的脚本，且当前首先用于 Apps Script IDE 执行；既有授权不受影响，其他执行场景将后续推出。

[原文](https://workspaceupdates.googleblog.com/2025/01/granular-oauth-consent-in-google-apps-script.html)
