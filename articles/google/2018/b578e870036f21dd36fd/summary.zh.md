---
article_id: b578e870036f21dd36fd
source_content_hash: 0f8c4abe0cfdc0088629cd503e5221220fdeda7418ad069ddf7babaf179c9610
generated_at: '2026-11-16T12:43:18+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0f8c4abe0cfdc0088629
source_anchor: we’re introducing three new Gmail privileges that G Suite super admins
  can grant to other users
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:17+00:00'
  source_content_hash: 0f8c4abe0cfdc0088629cd503e5221220fdeda7418ad069ddf7babaf179c9610
  reading_scope: full_text
---

# G Suite 新增三项 Gmail 委派管理员权限

博客介绍 G Suite 超级管理员可将三项 Gmail 权限委派给普通用户而无需授予超级管理员身份：(1) 邮件日志搜索，用于追踪邮件投递、查看策略影响和识别连接服务器 IP；(2) 访问管理员隔离区，可放行或阻止被隔离邮件，但不能查看或修改隔离设置；(3) 访问受限隔离区，仅限用户所在审核组的隔离区。委派方式是在管理控制台的“管理角色”中创建新角色并选择 Services > Gmail 下的具体权限。

**阅读价值：**帮助 G Suite 管理员将邮件安全运维（日志排查、隔离区审核）分配给非超级管理员，降低权限过度授予的风险。

**证据与限制：**发布于 2018 年 1 月，面向 Rapid 和 Scheduled 两个发布通道及所有 G Suite 版本，功能可见性完整推送需 1–3 天，仅影响管理员；为当时官方报告，现状以当前官方文档为准。

[原文](https://workspaceupdates.googleblog.com/2018/01/gmail-delegated-admin.html)
