---
article_id: 0a22a7cb3f0579faecad
source_content_hash: 028bffddde7312521f0273168825c973cf544b5939ec4ba954ccfc44d3e8e4ac
generated_at: '2026-11-16T11:43:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 028bffddde7312521f02
source_anchor: Locking a file makes sure reviewers can’t change a file
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:43:51+00:00'
  source_content_hash: 028bffddde7312521f0273168825c973cf544b5939ec4ba954ccfc44d3e8e4ac
  reading_scope: full_text
---

# Google Drive 可直接锁定文件

Google Drive 新增通过右键文件、选择“File information”并点击“Lock”来锁定文件的操作。锁定后，审阅者不能编辑文档，也不能添加评论或建议；具备编辑权限的用户可从上下文菜单解锁。该操作此前主要通过 Drive API 或文件审批实现。

**阅读价值：**适合在审阅或定稿阶段快速阻止文件被修改，直接使用 Drive 界面即可完成。

**证据与限制：**锁定文件需要编辑权限；锁定后任何人都不能编辑，直到文件被解锁。该博客介绍的是 2023 年向所有 Google Workspace 客户推出的功能。

[原文](https://workspaceupdates.googleblog.com/2023/09/lock-files-more-easily-in-google-drive.html)
