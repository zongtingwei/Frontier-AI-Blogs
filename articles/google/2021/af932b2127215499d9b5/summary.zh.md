---
article_id: af932b2127215499d9b5
source_content_hash: 0b905781e056e47f154ccd59bc657038d1552ab64a1f5a5395ee2a7d6e6b7608
generated_at: '2026-11-16T11:53:00+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 0b905781e056e47f154c
source_anchor: consolidated all login related audit events to a single location within
  the Workspace Admin Console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:58+00:00'
  source_content_hash: 0b905781e056e47f154ccd59bc657038d1552ab64a1f5a5395ee2a7d6e6b7608
  reading_scope: full_text
---

# 管理控制台集中显示登录相关审计事件

博客介绍 Google Workspace 管理控制台将所有登录相关审计事件集中到 Reports > Audit Log > Login 一处，涵盖两步验证、高级保护计划的启用/停用，密码、恢复问题、恢复手机、恢复邮箱的更改，以及域外邮件转发启用等事件。也可通过 Reports API 查看登录事件；Enterprise Plus 与 Education Plus 的超级管理员还可使用安全调查工具查看更详细信息并对可疑登录采取行动。

**阅读价值：**管理员可在一个位置集中审计用户账号的关键安全操作，无需在控制台多处切换；使用 Reports API 可进一步自动化查看登录事件。

**证据与限制：**仅描述 2021 年 3 月发布时的审计功能位置与可用范围；安全调查工具限于 Enterprise Plus 和 Education Plus 版本的超级管理员。

[原文](https://workspaceupdates.googleblog.com/2021/03/login-related-events-consolidated-within-admin-console.html)
