---
article_id: b80f29925b7cad8c1ee0
source_content_hash: 2af777a7d05bb1f1a87839e8ebe58ab98d540dc2be7d73990657f7b67782dc66
generated_at: '2026-11-16T11:35:02+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 2af777a7d05bb1f1a878
source_anchor: users can bypass manual file downloads and uploads and export data
  from ServiceNow directly into Sheets.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:01+00:00'
  source_content_hash: 2af777a7d05bb1f1a87839e8ebe58ab98d540dc2be7d73990657f7b67782dc66
  reading_scope: full_text
---

# ServiceNow 集成 Google Chat 支持服务与 Sheets 数据导出

博客介绍 ServiceNow 与 Google Chat、Sheets 的集成：用户可在 Chat 中用自然语言与 Virtual Agent 交互，获得自动支持，并在同一聊天窗口转接人工支持。Sheets 集成允许从 ServiceNow 列表直接导出数据，无需手动下载再上传文件。官方称两项集成当时已开放，面向所有 Workspace 客户、Individual 订阅用户及个人 Google 账户用户。

**阅读价值：**支持团队可在 Chat 中承接服务请求，业务人员可将 ServiceNow 数据直接导入 Sheets 进行整理和可视化。

**证据与限制：**Chat 集成需管理员安装，且 ServiceNow 必须为 Yokohama patch 6 或更新版本。Sheets 集成需 ServiceNow 管理员完成身份验证配置；用户首次导出及认证会话过期后须重新认证。原文未提供效率提升的量化评测。

[原文](https://workspaceupdates.googleblog.com/2025/08/servicenow-google-chat-google-sheets.html)
