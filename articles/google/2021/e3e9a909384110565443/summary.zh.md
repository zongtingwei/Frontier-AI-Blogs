---
article_id: e3e9a909384110565443
source_content_hash: d8d505419137a52a7c7eeb2dcf501c099f6665a1ae60a9bf08031c81023b2c52
generated_at: '2026-11-16T11:52:52+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d8d505419137a52a7c7e
source_anchor: The API will enable you to manage these accounts at scale, and automate
  sending of invites
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:51+00:00'
  source_content_hash: d8d505419137a52a7c7eeb2dcf501c099f6665a1ae60a9bf08031c81023b2c52
  reading_scope: full_text
---

# User Invitation API beta 自动化管理非受管账号加入流程

博客介绍 Cloud Identity API 新增 User Invitation API（开放 beta），可识别和管理非受管账号，即使用组织邮箱地址注册的个人 Google 账号。当组织开通 Google Workspace 或 Cloud Identity 并需配置同邮箱的受管账号时会产生冲突，该 API 可批量发送邀请，将账号转为受管状态，替代此前仅能通过管理控制台手动处理的方式。

**阅读价值：**管理员可用该 API 大规模自动化解决域名邮箱账号冲突，减少管理控制台手动操作；文档含设置与使用说明。

**证据与限制：**发布时为开放 beta，功能与行为可能变化；仅面向管理员，对最终用户无影响；不包含使用效果数据。

[原文](https://workspaceupdates.googleblog.com/2021/03/automate-unmanaged-users-onboarding-cloud-identity-api.html)
