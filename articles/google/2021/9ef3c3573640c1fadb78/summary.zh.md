---
article_id: 9ef3c3573640c1fadb78
source_content_hash: 8f43ce12837bf645d6c8dda707c316571d90a5344f01be93c2f0a661123b24be
generated_at: '2026-11-16T12:46:15+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 8f43ce12837bf645d6c8
source_anchor: Now, there's a separate "Settings" checkbox which allows you to assign
  privileges related to calendar settings separately from resource management.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:46:15+00:00'
  source_content_hash: 8f43ce12837bf645d6c8dda707c316571d90a5344f01be93c2f0a661123b24be
  reading_scope: full_text
---

# Google Calendar 管理员权限层级支持设置与资源管理分离

博客介绍 Admin console 中 Calendar 权限层级的调整：原先的“All Settings”同时控制日历设置和资源管理，现在新增独立的“Settings”复选框。管理员可据此分别委派建筑与资源管理、会议室洞察查看或日历设置修改权限。

**阅读价值：**适合按职责创建更细粒度的自定义管理员角色，降低授予过宽 Calendar 权限的需要。

**证据与限制：**现有预置角色和自定义角色不会受此次层级变化影响；管理员仍需在 Account > Admin roles > Calendar 中配置权限，功能面向管理员。

[原文](https://workspaceupdates.googleblog.com/2021/02/new-calendar-admin-privilege-hierarchy.html)
