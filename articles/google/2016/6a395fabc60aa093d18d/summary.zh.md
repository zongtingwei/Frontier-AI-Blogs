---
article_id: 6a395fabc60aa093d18d
source_content_hash: b0b7311d1534c323f6eebb5bfb674008161dbd9990e8799b989591a2b7aa57d8
generated_at: '2026-11-16T12:53:12+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: b0b7311d1534c323f6ee
source_anchor: super administrators can now manage suspended users’ data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:11+00:00'
  source_content_hash: b0b7311d1534c323f6eebb5bfb674008161dbd9990e8799b989591a2b7aa57d8
  reading_scope: full_text
---

# 超级管理员可管理已停用用户的 Google 日历

博客介绍，此前用户账号被停用后，其主日历任何人都无法读取或编辑，导致他人日历和会议室中残留失效活动。官方报告，超级管理员现可通过 Google Calendar 网页界面和 Calendar API 管理已停用用户的数据，包括删除失效活动或将活动转给新所有者。当时还提到正在开发针对已删除用户的类似功能。

**阅读价值：**管理员可据此清理离职员工留下的日历活动，重新分配团队活动与会议室，避免会议室资源被占用。

**证据与限制：**仅适用于已停用（非已删除）用户的账号；功能于 Rapid 与 Scheduled release 全量上线（1-3 天可见），仅影响管理员；属于当时的官方公告，功能现状需另行核实。

[原文](https://workspaceupdates.googleblog.com/2016/09/manage-your-suspended-users-google-calendars.html)
