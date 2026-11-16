---
article_id: 65d999b2f488c01fe7e8
source_content_hash: d16d74bb57831893697789bd92f677c0e42b89a87f41c9faf5a3d4dbfc4b8604
generated_at: '2026-11-16T12:45:36+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d16d74bb578318936977
source_anchor: Now, we’ve added the ability for admins to control who can view VirusTotal
  reports
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:36+00:00'
  source_content_hash: d16d74bb57831893697789bd92f677c0e42b89a87f41c9faf5a3d4dbfc4b8604
  reading_scope: full_text
---

# Alert Center 新增 VirusTotal 委派权限

博客介绍 Alert Center 的 VirusTotal 报告查看权限控制。此前拥有 Alert Center 权限的管理员可访问全部 VirusTotal 报告；更新后，管理员可以决定哪些管理员拥有查看权限。功能启用后，部分管理员可能失去访问权，超级管理员需在 Admin Privileges > View VirusTotal Reports 中重新授予。

**阅读价值：**适合将敏感威胁调查报告的访问范围限制在有适当职责的管理员内，并通过权限分工管理 VirusTotal 调查层。

**证据与限制：**博客明确说明 VirusTotal 仅作为告警之上的调查层，不直接用于检测或告警，且 Google 不向 VirusTotal 共享客户信息。功能只面向列出的 Workspace 版本，其他版本不可用。

[原文](https://workspaceupdates.googleblog.com/2022/05/delegated-admin-virustotal-privilege.html)
