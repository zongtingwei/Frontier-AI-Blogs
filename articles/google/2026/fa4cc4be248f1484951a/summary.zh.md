---
article_id: fa4cc4be248f1484951a
source_content_hash: 0ad086e951136a0bf25ed2a0a987f9af51b12bca2958fd7e7516db6e38148342
generated_at: '2026-11-16T11:33:40+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0ad086e951136a0bf25e
source_anchor: which removed any existing members from the local administrators group
  before adding the newly requested ones.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:40+00:00'
  source_content_hash: 0ad086e951136a0bf25ed2a0a987f9af51b12bca2958fd7e7516db6e38148342
  reading_scope: full_text
---

# Google Endpoint Management 调整 Windows 本地管理员权限控制

博客介绍，Google Endpoint Management 更新了受管 Windows 10 和 Windows 11 设备的管理员权限设置，简化配置，并提高保留本地管理员访问权限时管理特定 Workspace 用户的灵活性。原有“Replace”行为会先移除本地管理员组的所有现有成员，再加入指定的新成员；文章称更新当时已可用，但未说明新增选项的具体操作语义。

**阅读价值：**可用于检查设备权限策略是否需要保留现有本地管理员，并据此查阅管理文档调整配置。

**证据与限制：**正文未详述替代“Replace”的具体模式或迁移行为。适用版本列为 Business Plus、Enterprise Standard/Plus、Enterprise Essentials/Essentials Plus、Frontline Starter/Standard/Plus、Cloud Identity Premium、Education Standard/Plus 及 Endpoint Education 附加组件；无终端用户设置。

[原文](https://workspaceupdates.googleblog.com/2026/02/improvements-to-local-controls-Windows-devices.html)
