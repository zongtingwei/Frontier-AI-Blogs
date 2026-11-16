---
article_id: b6077732cd43bfce1ff7
source_content_hash: 39b1930fadd6060537e1fda389b3e75ed89c3b1349b4ca3c83778bcd7fed1c07
generated_at: '2026-11-16T12:41:24+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 39b1930fadd6060537e1
source_anchor: admins can automatically replace the domain name for synced users and
  groups in their Google cloud directory
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:24+00:00'
  source_content_hash: 39b1930fadd6060537e1fda389b3e75ed89c3b1349b4ca3c83778bcd7fed1c07
  reading_scope: full_text
---

# Directory Sync 可替换同步用户的域名

Directory Sync 允许管理员在同步 Google 云目录中的用户和群组时，自动将域名替换为 Google Workspace 账号中的已验证域名。管理员可以选择仅对新同步对象生效，或同时应用于新对象和此前已同步对象；该功能以开放 beta 提供，无需报名。

**阅读价值：**适合外部目录域名与 Google Workspace 使用域名不同的组织，在同步过程中统一用户和群组的云目录域名。

**证据与限制：**功能处于开放 beta；需要管理员在 Admin console 的 Directory Sync 中配置，终端用户没有影响。

[原文](https://workspaceupdates.googleblog.com/2023/06/directory-sync-replace-domain-name.html)
