---
article_id: fcd067ac79fbde71aadd
source_content_hash: c104fcf844d2be9ba6fc238114afc77e18cd9a73de3787deb017c650359543eb
generated_at: '2026-11-16T12:41:17+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c104fcf844d2be9ba6fc
source_anchor: users who still have two different profile photos will be migrated
  to a single profile photo
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:17+00:00'
  source_content_hash: c104fcf844d2be9ba6fc238114afc77e18cd9a73de3787deb017c650359543eb
  reading_scope: full_text
---

# 个人资料照片更新：统一用户照片并新增管理员控制

博客介绍 Google 统一用户资料照片的显示方式：自2020年8月25日起，仍保留 Gmail 照片与 Google 账户照片两套头像的用户将自动迁移为单一照片（保留当前 Google 账户照片），无需用户操作。管理员可通过管理控制台或 Admin SDK Directory API 为用户添加、替换或删除资料照片；旧照片存于 Album Archive（get.google.com/albumarchive）。用户自行更新的照片对所有 Google 产品可见，管理员添加的照片仅对组织内用户及其外部互动对象可见。

**阅读价值：**管理员可了解统一迁移无需操作、如何通过控制台或 API 管理照片，以及两种照片的可见性差别，便于规划头像管理策略。

**证据与限制：**迁移为扩展发布，可能超过15天；用户与管理员设置照片的可见范围不同，且管理员可另行控制用户是否可自行更改照片。

[原文](https://workspaceupdates.googleblog.com/2020/08/profile-photo-update-admin-controls.html)
