---
article_id: 5b6d8569275f1c3f7d2b
source_content_hash: eef032c23fb88326b202d6c8a14cdd036b36c89e8775bb899856761b0d5d3002
generated_at: '2026-11-16T11:40:10+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: eef032c23fb88326b202
source_anchor: Previously, download activity for files triggered by the use of Google
  Workspace APIs was not visible
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:40:10+00:00'
  source_content_hash: eef032c23fb88326b202d6c8a14cdd036b36c89e8775bb899856761b0d5d3002
  reading_scope: full_text
---

# 为 API 驱动的 Drive 下载操作新增审计日志

博客介绍将由 Google Workspace API 触发的 Drive 文件下载记录加入 security investigation tool 和 audit and investigation tool。此前这类下载活动不会作为 Drive 日志事件显示，新增记录扩大了管理员识别和处理安全、隐私问题的能力。

**阅读价值：**管理员可在相关调查工具中检索 API 驱动的下载事件，追踪用户活动并开展安全或隐私事件分诊。功能默认开启，无需配置。

**证据与限制：**可搜索范围取决于 Workspace 版本、管理员权限和数据源；原文说明可对所有用户执行搜索，但未改变其他访问限制。

[原文](https://workspaceupdates.googleblog.com/2024/05/audit-logs-for-API-based-actions.html)
