---
article_id: aa0c8c99213f8a095c83
source_content_hash: e64d90486b8e4e7d84b5e6da844235feb37355dcece79ed31df65784e9b2a03e
generated_at: '2026-11-16T12:41:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: e64d90486b8e4e7d84b5
source_anchor: Google Calendar will redirect bookers to Stripe, does not process or
  store any payment info
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:50+00:00'
  source_content_hash: e64d90486b8e4e7d84b5e6da844235feb37355dcece79ed31df65784e9b2a03e
  reading_scope: full_text
---

# Google Calendar 支持付费预约

Google Calendar 将付费预约整合到预约日程中，预约提供者可连接 Stripe 并设定价格，预约者在预订页面选择时间并输入信用卡信息。Calendar 会将用户重定向到 Stripe，不处理或存储支付信息，也不收取平台费用；取消和退款由提供者和预约者通过 Stripe 控制面板处理。该功能面向多个 Workspace 版本及 Workspace Individual，管理员默认设置因版本而异。

**阅读价值：**提供咨询、课程或其他预约服务的用户可在预约时收取预付款，利用 Stripe 处理支付，并在 Calendar 中管理预约时间与付款设置。

**证据与限制：**Google 不处理或存储信用卡等支付信息，也不能协助支付或退款问题；取消和退款需由双方在 Stripe 控制面板完成。Business Standard 默认开启，其他版本通常需管理员启用，且发布按域分阶段进行。

[原文](https://workspaceupdates.googleblog.com/2023/07/paid-appointment-bookings-in-google-calendar.html)
