---
article_id: 96f0b3ac750a4a406194
source_content_hash: 8c73735a8459ceead1a72575a10996e1084310fe2ab9652a1003aa03d9ea0586
generated_at: '2026-11-16T12:50:54+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 8c73735a8459ceead1a7
source_anchor: Users with the Content manager role will be able to edit, reorganize,
  and delete content in a Team Drive
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:50:54+00:00'
  source_content_hash: 8c73735a8459ceead1a72575a10996e1084310fe2ab9652a1003aa03d9ea0586
  reading_scope: full_text
---

# Team Drives 新增内容管理员角色并更新角色名称

Team Drives 将“Full access”“Edit access”“Comment access”和“View access”分别改名为 Manager、Contributor、Commenter 和 Viewer，并新增 Content manager。Content manager 可编辑、整理和删除内容，但不能修改成员或设置；此前选择自动迁移的组织，其内部“Edit access”用户和群组将转为该角色，外部用户通常不会迁移。

**阅读价值：**管理员可据此重新理解 Team Drives 权限，使用 Content manager 分离内容管理与成员设置权限，并检查自动迁移后的成员角色。

**证据与限制：**自动迁移的选择窗口已经关闭；外部成员是否迁移取决于其所属群组是否同时包含内部用户。角色管理仅适用于部分 G Suite 版本，且需使用博客列出的最低软件版本。

[原文](https://workspaceupdates.googleblog.com/2018/10/new-team-drives-role-and-names-migration.html)
