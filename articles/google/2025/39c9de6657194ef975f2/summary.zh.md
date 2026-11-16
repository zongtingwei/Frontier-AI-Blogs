---
article_id: 39c9de6657194ef975f2
source_content_hash: 2245669a108ffc731eb13906fd23c30ac87335ed8cb205cf4f29febbcda77587
generated_at: '2026-11-16T11:38:50+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 2245669a108ffc731eb1
source_anchor: we’re expanding IRM to be applicable to all users, including file writers
  and owners
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:50+00:00'
  source_content_hash: 2245669a108ffc731eb13906fd23c30ac87335ed8cb205cf4f29febbcda77587
  reading_scope: full_text
---

# Google Drive 增强型 IRM 将下载、打印和复制限制扩展至所有角色

博客介绍通过 DLP 规则应用的增强型 IRM，将原本仅针对查看者和评论者的限制扩展到所有用户，包括编辑者与所有者，并移除 Drive、Docs、Sheets 和 Slides 各平台的下载、打印及复制入口。受限编辑者和所有者仍可在同一文档内复制粘贴，但不能粘贴到文档外；管理员设置优先于所有者设置，当时计划于2025年1月9日起逐步推出，最长15天可见。

**阅读价值：**可用于设计敏感文件的权限策略，在保留文档内编辑操作的同时，限制拥有写权限者通过所列功能导出内容。

**证据与限制：**只有管理员能对所有角色设置 IRM，所有者仍只能限制查看者和评论者。普通 IRM 面向所有 Workspace 客户，但 DLP 与情境感知访问条件仅面向原文列出的企业、教育、Frontline Standard 和 Enterprise Essentials 等版本；原文未证明可阻止所有形式的数据外泄。

[原文](https://workspaceupdates.googleblog.com/2025/01/enhanced-irm-for-google-drive-data-loss-prevention.html)
