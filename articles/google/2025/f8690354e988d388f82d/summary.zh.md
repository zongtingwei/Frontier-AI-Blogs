---
article_id: f8690354e988d388f82d
source_content_hash: cd8a2eea0ccb486c07f6e503a9f58f530d81b3b68c8904fac141578d0cf89df3
generated_at: '2026-11-16T11:35:25+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: cd8a2eea0ccb486c07f6
source_anchor: Editors and owners can still edit the document itself, however they
  can only copy and paste
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:23+00:00'
  source_content_hash: cd8a2eea0ccb486c07f6e503a9f58f530d81b3b68c8904fac141578d0cf89df3
  reading_scope: full_text
---

# Google Drive 扩展文件所有者与共享云端硬盘管理员的 IRM 控制

博客介绍了 Drive 信息权限管理（IRM）的扩展：个人文件所有者和共享云端硬盘管理员也可限制有编辑权限的用户打印、复制和下载文件。编辑者与所有者仍可编辑，但只能在同一文档内复制粘贴内容；启用后，各平台 Drive、Docs、Sheets 和 Slides 的相关操作入口会移除，管理员设置优先于文件所有者设置，DLP 规则施加的 IRM 可覆盖包括所有者在内的全部用户。

**阅读价值：**为需要保留编辑协作、同时限制文件导出和内容复制的团队提供权限配置参考，并明确管理员规则的优先级。

**证据与限制：**原文将 IRM 描述为帮助防止泄露，未证明能阻止所有泄露途径。IRM 当时面向全部 Workspace 客户，但 DLP 规则和情境感知访问条件仅限列出的版本；发布预计从2025年7月8日持续至8月5日。

[原文](https://workspaceupdates.googleblog.com/2025/07/more-irm-controls-for-file-owners-and-shared-drive-managers.html)
