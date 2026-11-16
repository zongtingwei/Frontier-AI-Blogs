---
article_id: e5e1ca1dd60ce99cc429
source_content_hash: 3fff1a71db31ede7b75a503e35990b11ec8028bb31b891ab8e40d0df2a7b2355
generated_at: '2026-11-16T12:44:57+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 3fff1a71db31ede7b75a
source_anchor: allow users to book resources that are shared as ‘See only free/busy’
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:56+00:00'
  source_content_hash: 3fff1a71db31ede7b75a503e35990b11ec8028bb31b891ab8e40d0df2a7b2355
  reading_scope: full_text
---

# Google Calendar 允许预订共享为“仅查看忙闲”的资源

博客介绍 Google Apps 管理员此前在二级日历内部共享选项设为 Hide event details 时，新建日历资源默认以 See only free/busy 共享，用户无法预订，需管理员手动改为 See all event details。此次在 Admin console 新增设置，允许用户预订共享为“仅查看忙闲”的资源，使管理员默认隐藏敏感活动信息的同时不妨碍预订，也无需逐个修改资源共享设置。

**阅读价值：**帮助管理员在保护活动详情隐私的同时让用户正常预订会议室等资源，减少逐资源配置的手工操作。

**证据与限制：**该设置对现有 Apps 客户默认关闭，现有资源预订配置不受影响；仅面向管理员；属当时产品公告。

[原文](https://workspaceupdates.googleblog.com/2016/01/book-resources-that-are-shared-as-see.html)
