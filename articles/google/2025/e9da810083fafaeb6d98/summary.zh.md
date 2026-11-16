---
article_id: e9da810083fafaeb6d98
source_content_hash: fc3910deac48756726a1e5730a5aa7fdb90c729c74cd46ac5dc9629a2f308494
generated_at: '2026-11-16T11:36:54+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: fc3910deac48756726a1
source_anchor: Instead of being asked to authorize all requested permissions at once,
  users can selectively grant access
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:53+00:00'
  source_content_hash: fc3910deac48756726a1e5730a5aa7fdb90c729c74cd46ac5dc9629a2f308494
  reading_scope: full_text
---

# HTTP 版 Google Workspace 插件支持逐项 OAuth 授权

博客介绍基于 HTTP 端点的 Workspace 插件采用细粒度 OAuth 同意界面，用户可逐项授予权限范围，按实际使用的应用授权；调用未授权功能、增加权限或撤销访问后，插件可能再次请求同意。公告规定2025年5月27日之后新建的插件必须支持，现有插件须在12月1日前适配；推送从5月6日开始，预计5月31日完成。

**阅读价值：**为插件开发者安排权限适配提供时间表，并帮助设计部分授权下的功能访问和后续补充授权流程。

**证据与限制：**当时不适用于管理员首次安装、通过管理控制台更新插件权限或以 Apps Script 构建的 Workspace 插件。新界面仅用于新增 OAuth 授权，已有授权不受影响；管理员控制项未变更。

[原文](https://workspaceupdates.googleblog.com/2025/05/granular-oauth-consent-in-http-google-workspace-add-ons.html)
