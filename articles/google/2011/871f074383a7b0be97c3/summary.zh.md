---
article_id: 871f074383a7b0be97c3
source_content_hash: 9fafb54c4de1c7b0c3413dd2cce213deb72169bebc4c0b3a2cdfdd84a54bd587
generated_at: '2026-11-16T12:45:55+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 9fafb54c4de1c7b0c341
source_anchor: Added the ability to synchronize only passwords that have changed since
  the previous sync
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:54+00:00'
  source_content_hash: 9fafb54c4de1c7b0c3413dd2cce213deb72169bebc4c0b3a2cdfdd84a54bd587
  reading_scope: full_text
---

# Google Apps Directory Sync 工具新版本发布

博客介绍 Google Apps Directory Sync 工具当时发布的新版本改进：支持仅同步自上次同步后变更的密码、可阻止同步挂起/删除 LDAP 服务器中不存在的管理员账户、改进同步模拟 UI 性能、支持 Base64 编码密码、日志默认 UTF-8 编码以支持非 ISO 字符、日志级别菜单按详细程度降序显示，以及新增对因当前配置未被删除的挂起账户的日志记录。

**阅读价值：**管理员在配置 LDAP 同步时，可据此了解新工具的密码增量同步、管理员账户保护和日志改进，帮助减少误删账户并提升同步效率。

**证据与限制：**信息为 2011 年工具版本公告，功能状态以当时发布说明为准；适用版本为 Google Apps、Business、Government 和 Education。

[原文](https://workspaceupdates.googleblog.com/2011/11/new-version-of-google-apps-directory.html)
