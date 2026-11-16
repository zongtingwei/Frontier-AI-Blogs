---
article_id: 4baf6b4124d7162bb776
source_content_hash: c45a11e3a12816aac13e5116a01fc7bb5294c0750ba09025f1eca64eac75fb61
generated_at: '2026-11-16T12:48:25+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c45a11e3a12816aac13e
source_anchor: When a user joins a Google Group, they’ll now receive an email listing
  the shared calendars they can access
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:25+00:00'
  source_content_hash: c45a11e3a12816aac13e5116a01fc7bb5294c0750ba09025f1eca64eac75fb61
  reading_scope: full_text
---

# 加入 Google Group 后自动发现关联共享日历

用户加入含共享日历的 Google Group 后，通常会在一小时内收到列出可访问日历的电子邮件，并可一键将这些日历加入自己的日历列表。该功能减少新成员寻找相关日历以及现有成员手动共享的步骤；如果群组关联的共享日历超过 100 个，新成员不会收到邮件。

**阅读价值：**适合团队 onboarding，让新成员自动发现因群组成员身份获得的项目、部门或团队日历。

**证据与限制：**功能默认发送通知且没有管理员控制项；超过 100 个共享日历时不发送邮件，博客未说明其他筛选或排序机制。

[原文](https://workspaceupdates.googleblog.com/2020/07/automatically-see-shared-calendars.html)
