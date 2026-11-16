---
article_id: 378f93d70457cab48f83
source_content_hash: 4eadf2fe2355fcd812f0320bfb3c677a384509a189654942fcd6937d520b216a
generated_at: '2026-11-16T12:43:13+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4eadf2fe2355fcd812f0
source_anchor: These cards surface profile information when a user hovers over another
  user
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:13+00:00'
  source_content_hash: 4eadf2fe2355fcd812f0320bfb3c677a384509a189654942fcd6937d520b216a
  reading_scope: full_text
---

# G Suite 应用新增用户资料信息卡片

博客介绍 G Suite 网页版应用（当时包括 Google+ 和 Calendar）新增人员信息卡片：用户将光标悬停在其他用户姓名或头像上时，可查看职位、工位位置、部门、联系方式及内部目录链接等信息。管理员可通过管理控制台、Google Cloud Directory Sync 或 Admin SDK 填充数据，也可在 Directory 设置中把部分字段编辑权委托给用户在 aboutme.google.com 自行编辑。卡片当时已在网页版 Google Calendar 和 Google+ 上线，其他产品将在数月内逐步推出。

**阅读价值：**帮助 G Suite 管理员了解如何为组织填充用户资料数据以启用信息卡片，并指导选择 Admin 控制台、目录同步或 Admin SDK 等填充途径。

**证据与限制：**信息基于 2018 年 4 月官方更新公告，反映当时 G Suite 的功能状态；Calendar 利用办公位置推荐会议室等功能当时尚未上线。

[原文](https://workspaceupdates.googleblog.com/2018/04/user-profile-cards-across-gsuite.html)
