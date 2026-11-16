---
article_id: 5f14c3914fc49968e7e9
source_content_hash: 703d9aeaa288a8ce3ec7525ff7ddf1918acbeeb98eac7348dac31134e1edddbe
generated_at: '2026-11-16T12:43:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 703d9aeaa288a8ce3ec7
source_anchor: real-time free/busy lookups between the two systems within the same
  organization on both mobile and web
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:45+00:00'
  source_content_hash: 703d9aeaa288a8ce3ec7525ff7ddf1918acbeeb98eac7348dac31134e1edddbe
  reading_scope: full_text
---

# Google 日历与 Microsoft Exchange 互操作改进

博客介绍 Google 日历互操作（Calendar Interop）当时新增实时空闲/忙碌查询，支持同一组织内 Google Calendar 与 Microsoft Exchange Server（含 Office 365）之间在移动端和网页端互相查看对方空闲状态，结果分别显示在 Google 日历的“Find a Time”和 Outlook 的 Scheduling Assistant 中。管理员可在管理控制台的 Calendar Interop management 中启用，并可使用新的一键故障排查工具和管理控制台报告区中的按用户互操作日志；已配置旧版的客户需迁移到新设置。

**阅读价值：**帮助混合使用 G Suite 与 Exchange 的组织管理员配置实时空闲/忙碌查询，并用排查工具和日志定位配置问题。

**证据与限制：**需管理员先在管理控制台完成域级设置；完整 rollout 1–3 天内可见；影响对象仅为管理员，需管理员操作。

[原文](https://workspaceupdates.googleblog.com/2017/07/improvements-to-google-calendar-interop.html)
