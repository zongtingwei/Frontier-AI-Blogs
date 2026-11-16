---
article_id: 2ad38c50e221887e509d
source_content_hash: 7514cf56e118065fa62d05f605461a7f969e0de3152432ef46a151c2dc4d4187
generated_at: '2026-11-16T12:42:02+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 7514cf56e118065fa62d
source_anchor: we’re combining the two options in an updated
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:01+00:00'
  source_content_hash: 7514cf56e118065fa62d05f605461a7f969e0de3152432ef46a151c2dc4d4187
  reading_scope: full_text
---

# Google Calendar 改进会议室推荐：结合办公地点信息

博客介绍 Google Calendar 将原先两种会议室推荐方式（常用房间列表和基于参会者办公地点的结构化会议室推荐）合并为更新后的结构化会议室设置。系统在所有推荐中都会考虑用户设置的办公地点；若地点数据不可用，则基于常用房间推荐。回复“是，线上参加”或“不参加”的用户不会被分配会议室，以更高效地管理会议室资源。

**阅读价值：**管理员可据此了解启用条件（需开启 working location 或设置主办公楼），最终用户可了解推荐逻辑及手动选择房间的方法。

**证据与限制：**依赖管理员启用办公地点功能或设置主办公楼；Rapid Release 域自 2023 年 7 月 17 日起、Scheduled Release 域自 7 月 31 日起逐步推出，最长需 15 天。

[原文](https://workspaceupdates.googleblog.com/2023/07/improved-meeting-room-suggestions-in-google-calendar.html)
