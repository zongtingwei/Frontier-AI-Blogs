---
article_id: bdb0ca4ac21c22893133
source_content_hash: ff5624cc1e9ae0d26b93b8b861b04250f358c4598dc9e346470077a814135e3b
generated_at: '2026-11-16T12:41:30+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ff5624cc1e9ae0d26b93
source_anchor: gives admins the ability to enable or disable user access to AppSheet
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:29+00:00'
  source_content_hash: ff5624cc1e9ae0d26b93b8b861b04250f358c4598dc9e346470077a814135e3b
  reading_scope: full_text
---

# Google Workspace 管理控制台新增 AppSheet 访问控制设置

博客介绍当时于 2020 年 12 月 14 日起，Google Workspace 管理员可在管理控制台的 Additional Google services 部分看到新的 AppSheet 控制项，可在域名、组织部门（OU）、群组或用户级别启用或禁用用户访问。新控制的默认值取决于“管理未单独受控服务的访问”设置及是否有 AppSheet 付费订阅，例如已付费订阅时默认对所有人开启。关闭该服务会禁用所有应用创建者和用户的访问并停止应用运行，管理员可通过 Token Audit Log 查询组织内使用 AppSheet 的用户。

**阅读价值：**管理员可据此了解各默认配置情形、影响通知邮件的发送条件（2021 年 1 月 5 日前）、关闭服务的影响，以及在 Reports > Audit Log > Token 中筛选 Application name 为 AppSheet 查找使用者。

**证据与限制：**博客描述的是 2020 年 12 月至 2021 年 2 月间的发布进度（其间曾于 2021 年 1 月 12 日暂停、2 月 8 日恢复，2 月 25 日宣布完成），不反映当前产品状态；适用范围限定于所列 Google Workspace 和 G Suite 订阅版本。

[原文](https://workspaceupdates.googleblog.com/2020/11/admin-control-appsheet.html)
