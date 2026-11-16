---
article_id: 85368fc01233b983a21b
source_content_hash: 2f6e921187452d1660ff033944fd79f7b7c0615a31df7a1bde9022c63b3a116a
generated_at: '2026-11-16T12:44:06+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 2f6e921187452d1660ff
source_anchor: all users currently in and subsequently added to that OU will receive
  that license
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:05+00:00'
  source_content_hash: 2f6e921187452d1660ff033944fd79f7b7c0615a31df7a1bde9022c63b3a116a
  reading_scope: full_text
---

# Google Apps 支持按组织单位自动分配许可证

博客介绍当时 Google Apps 推出组织单位 (OU) 级别的 Auto-Licensing 功能：为某 OU 中的产品开启后，现有及后续加入该 OU 的用户都会自动获得许可证，子 OU 用户也会继承，除非覆盖设置。此前 OU 级别许可证不会自动应用到新用户，域名级自动分配仍然可用。

**阅读价值：**组织复杂的大型企业管理员可减少新员工入职时手动分配许可证的工作，设置位于管理控制台的 Billing > Subscriptions。

**证据与限制：**2016年3月的历史功能公告，仅影响管理员；需自行决定是否覆盖子 OU 继承设置。

[原文](https://workspaceupdates.googleblog.com/2016/03/automatically-assign-google-apps.html)
