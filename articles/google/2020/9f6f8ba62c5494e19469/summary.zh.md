---
article_id: 9f6f8ba62c5494e19469
source_content_hash: f66a006a4c2fad694af02b92b938d74840753f879aabef9c4afc466643e3ace0
generated_at: '2026-11-16T12:54:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f66a006a4c2fad694af0
source_anchor: super admins who enable “Super admin account recovery”
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:59+00:00'
  source_content_hash: f66a006a4c2fad694af02b92b938d74840753f879aabef9c4afc466643e3ace0
  reading_scope: full_text
---

# 超级管理员自助找回密码及安全设置新界面

博客介绍 G Suite 新增“Super admin account recovery”设置：启用后超级管理员若已添加恢复选项，可在登录页点击“Forgot password?”自助找回账户，无需联系其他管理员或 Google 支持。同时 Admin console 中的部分基础安全设置开始逐步迁移到卡片式新界面，多数变更不影响原有配置。

**阅读价值：**解决超级管理员被锁账户时需依赖其他管理员或客服的痛点，加快恢复工作；管理员可在域、OU 或群组级别启用该恢复设置。

**证据与限制：**多数现有和新客户默认关闭该设置；超级管理员少于3人或用户少于500的现有客户默认开启以保持既有行为；界面迁移为逐步进行，若需变更工作流官方会另行通知。信息为2020年1月官方博客当时状态。

[原文](https://workspaceupdates.googleblog.com/2020/01/password-recovery-for-gsuite-super-admins.html)
