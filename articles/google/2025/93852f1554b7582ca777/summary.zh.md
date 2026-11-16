---
article_id: 93852f1554b7582ca777
source_content_hash: 0ac99c0254f0378277a136b7c5028eafb881830b41e9d42c52c666f4061aac19
generated_at: '2026-11-16T11:35:07+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 0ac99c0254f0378277a1
source_anchor: This update lets you grant calendar access independently of Google
  Meet hardware privileges.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:04+00:00'
  source_content_hash: 0ac99c0254f0378277a136b7c5028eafb881830b41e9d42c52c666f4061aac19
  reading_scope: full_text
---

# Google Meet 硬件管理权限与全组织日历读写权限分离

博客宣布，自2025年10月15日起，“Manage Google Meet hardware and calendars”权限将不再附带组织全部日历的读写权限，但仍可管理 Meet 硬件并为设备分配日历。仅管理硬件的管理员无需操作；若仍需原有的全面日历控制，须在该日期前另行授予 Calendar 应用的“Manage Calendars”权限，以分开授权硬件管理和日历访问。

**阅读价值：**可作为管理员角色审查和权限迁移的依据，识别哪些硬件管理员确实需要全组织日历访问。

**证据与限制：**适用于拥有 Google Meet 硬件的 Workspace 客户，不影响终端用户。单独授予 Manage Calendars 仍会开放组织全部日历的完整读写权限，并非细粒度日历授权。

[原文](https://workspaceupdates.googleblog.com/2025/09/changes-meet-hardware-calendar-admin-privilege.html)
