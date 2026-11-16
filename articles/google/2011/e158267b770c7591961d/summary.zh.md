---
article_id: e158267b770c7591961d
source_content_hash: 52e39263051522d564481cf0d24df8d42a3142e42fff0b57f1a7096d78558cd6
generated_at: '2026-11-16T12:45:58+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 52e39263051522d56448
source_anchor: Migrate events with full attendee details, but with no attendee fan-out
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:57+00:00'
  source_content_hash: 52e39263051522d564481cf0d24df8d42a3142e42fff0b57f1a7096d78558cd6
  reading_scope: full_text
---

# Google Apps Migration for Lotus Notes 工具 3.1.4 版发布

博客介绍 Google Apps Migration for Lotus Notes 工具当时发布 3.1.4 版：新增日历迁移测试模式，可迁移包含完整参会者详情但无参会者扩散的事件，测试模式迁移的事件在 Google 日历中会被明确标识；同时缩小 Migration Status 视图索引的大小和存活期以提升用户邮箱性能，并有若干 UI 改进。

**阅读价值：**从 Lotus Notes 迁移到 Google Apps 的管理员可利用日历迁移测试模式，在不向参会者扩散通知的情况下验证日历事件迁移效果。

**证据与限制：**信息为 2011 年版本公告，功能状态以当时发布说明为准；适用版本仅限 Google Apps for Business、Government 和 Education。

[原文](https://workspaceupdates.googleblog.com/2011/11/new-version-of-google-apps-migration_14.html)
