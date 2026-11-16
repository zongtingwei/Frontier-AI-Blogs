---
article_id: 3157914afc3185865f8f
source_content_hash: 45bb3ccc500ee9fcc9fb2b859b96e7ef9b828266f34d3dad2d6f07f8101711d8
generated_at: '2026-11-16T11:35:04+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 45bb3ccc500ee9fcc9fb
source_anchor: Limited access will not be applied to items that have the setting turned
  off after October 8, 2025.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:04+00:00'
  source_content_hash: 45bb3ccc500ee9fcc9fb2b859b96e7ef9b828266f34d3dad2d6f07f8101711d8
  reading_scope: full_text
---

# Google Drive 调整共享目录权限继承与受限访问

博客宣布自2025年9月22日起逐步取消共享文件夹内单独限制文件或子文件夹访问的原有方式，改用受限访问文件夹设置。关闭“编辑者可更改权限和共享”仍阻止编辑者直接共享，但所有者将项目放入共享文件夹后，父文件夹权限变更仍会传递至该项目，不再仅限所有者作出的变更；10月8日起为此前已关闭该设置的项目施加受限访问，保留仅所有者可共享，而此后关闭设置的项目不自动获得该保护。

**阅读价值：**可用于审查共享目录的权限继承、编辑者共享限制与历史项目保护，明确哪些访问限制需要通过文件夹层级管理。

**证据与限制：**这是当时宣布的全系统逻辑调整，适用于所有 Workspace、Workspace Individual 和个人账号，官方称无需立即操作；9月22日开始的两项变更均计划最多15天推出。原文未展开单个文件限制访问的替代步骤，不能推断关闭编辑者共享就能阻止父文件夹权限传播。

[原文](https://workspaceupdates.googleblog.com/2025/09/upcoming-change-to-drive-sharing.html)
