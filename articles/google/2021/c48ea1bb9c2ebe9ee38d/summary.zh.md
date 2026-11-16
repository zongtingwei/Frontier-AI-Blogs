---
article_id: c48ea1bb9c2ebe9ee38d
source_content_hash: 48403ce234ecceaf577f51705caa8f494cf35dec277cf3f9bb79a1fc863ce479
generated_at: '2026-11-16T11:52:53+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 48403ce234ecceaf577f
source_anchor: regulate, audit, and monitor groups used for permission and access
  control purposes by simply adding the security label
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:52+00:00'
  source_content_hash: 48403ce234ecceaf577f51705caa8f494cf35dec277cf3f9bb79a1fc863ce479
  reading_scope: full_text
---

# Google 安全群组正式发布：为权限控制群组添加 security 标签

博客宣布安全群组正式可用，通过为群组添加 security 标签，可对用于权限和访问控制的群组进行规范、审计和监控。管理员可通过 Cloud Identity Groups API 将群组指定为安全群组，之后用 Admin SDK Groups API、管理控制台或 Cloud Identity Groups API 管理。该功能自 2021 年 2 月 9 日起全面推出。

**阅读价值：**管理员可据此了解如何将现有群组转为安全群组（API 与控制台路径）、文档链接及适用的广泛版本范围，用于加强群组权限与访问控制的治理。

**证据与限制：**该功能无最终用户设置；博客仅概述发布信息与操作入口，具体审计能力细节需参考 beta 公告与 API 文档。

[原文](https://workspaceupdates.googleblog.com/2021/02/security-groups-now-generally-available.html)
