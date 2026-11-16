---
article_id: ccf5e3814079d71979b7
source_content_hash: 1be417af4287f499ce3e31fcd8bff68fe2c0933d17392ffee7743c5b6b54d760
generated_at: '2026-11-16T11:31:40+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1be417af4287f499ce3e
source_anchor: as the content in your Drive files evolves, the information within
  the notebook updates automatically to match.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:39+00:00'
  source_content_hash: 1be417af4287f499ce3e31fcd8bff68fe2c0933d17392ffee7743c5b6b54d760
  reading_scope: full_text
---

# NotebookLM 引入 Google Drive 来源自动同步

博客介绍 NotebookLM 自动同步 Google Drive 来源：此前导入的 Docs、Sheets 或 Slides 文件发生变化后需要手动更新，新机制会让笔记本中的资料随源文件自动更新。用户失去文件访问权限后，该来源无法继续使用，但会保留申请访问的链接；文件从 Drive 删除后，也会从笔记本移除。公告计划自2026年5月26日起延长推出，功能可见性可能超过15天。

**阅读价值：**适合持续更新的文档分析与资料整理，可减少手动同步操作，并让来源可用性随文件权限和删除状态变化。

**证据与限制：**该功能没有独立的管理员控制或用户设置；公告覆盖所有可访问 NotebookLM 的 Workspace 客户及个人 Google 账号用户。原文未说明同步延迟，也未提供生成答案准确性的验证。

[原文](https://workspaceupdates.googleblog.com/2026/05/keep-your-sources-up-to-date-with-automatic-Drive-syncing-in-NotebookLM.html)
