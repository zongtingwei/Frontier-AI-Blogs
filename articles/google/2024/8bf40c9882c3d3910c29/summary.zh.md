---
article_id: 8bf40c9882c3d3910c29
source_content_hash: 70337a011f774633e95c28111b873cf29f54502b7fe6793450400333977f08ef
generated_at: '2026-11-16T12:41:52+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 70337a011f774633e95c
source_anchor: audit logs in Google Drive for activity triggered by Gemini for Google
  Workspace
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:52+00:00'
  source_content_hash: 70337a011f774633e95c28111b873cf29f54502b7fe6793450400333977f08ef
  reading_scope: full_text
---

# Gemini for Google Workspace 活动新增审计日志

博客宣布管理员现可在 Google Drive 审计日志中查看由 Gemini for Google Workspace 触发的活动的新日志。例如当 Gemini 响应用户查询访问一组文件时，Drive 日志事件中会为每个被访问的文件生成“item content accessed”事件。日志默认开启，相关事件自动出现在日志中，无需管理员操作。

**阅读价值：**管理员可借此透明了解 Gemini 和 Gemini 应用如何利用 Drive 中的内容，为安全和合规提供细粒度的可见性。

**证据与限制：**日志聚焦 Gemini 代表用户访问 Drive 文件的场景，搜索能力取决于 Workspace 版本、管理权限和数据源；可搜索所有用户，不受其版本限制。

[原文](https://workspaceupdates.googleblog.com/2024/06/adding-audit-logs-for-gemini-for-google-workspace-activity.html)
