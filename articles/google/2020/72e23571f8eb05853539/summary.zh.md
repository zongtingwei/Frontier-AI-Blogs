---
article_id: 72e23571f8eb05853539
source_content_hash: 5b30e628af31a333a90c8d63cf8630fdb83a3bd6df48818c25bc6453e84a411e
generated_at: '2026-11-16T12:42:03+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 5b30e628af31a333a90c
source_anchor: Shortcuts are pointers to content that can be stored in another folder
  or drive
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:02+00:00'
  source_content_hash: 5b30e628af31a333a90c8d63cf8630fdb83a3bd6df48818c25bc6453e84a411e
  reading_scope: full_text
---

# Google Drive 快捷方式正式发布：指向任意文件或文件夹

博客介绍，Drive 快捷方式从 beta 转为正式发布，向所有 G Suite 客户和个人 Google 账号用户推出。快捷方式是指向存储在其他文件夹、共享云端硬盘或个人"我的云端硬盘"中内容的指针，拥有文件夹访问权的人可见，但打开仍需对原文件有相应权限。官方同时宣布自2020年9月30日起，"我的云端硬盘"中文件不能再存放在多个文件夹（含 Drive API），现存多位置文件将逐步迁移为快捷方式。

**阅读价值：**说明快捷方式的权限模型与"添加快捷方式"替代"添加到我的云端硬盘"的变化，帮助用户组织跨盘内容，提醒开发者为 API 变更做准备。

**证据与限制：**为2020年3月的功能公告，发布时间和版本要求（如 Android 2.20.10、iOS 4.2020.08）为当时信息。

[原文](https://workspaceupdates.googleblog.com/2020/03/shortcuts-for-google-drive.html)
