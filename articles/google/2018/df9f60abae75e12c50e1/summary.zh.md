---
article_id: df9f60abae75e12c50e1
source_content_hash: 46592f7a496e58c312ab51798158296f678c70ff70d3f52b2c34b153f8ae81d7
generated_at: '2026-11-16T12:53:45+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 46592f7a496e58c312ab
source_anchor: 'Two types of actions are logged as events: someone sharing a file
  stored in Google Drive'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:43+00:00'
  source_content_hash: 46592f7a496e58c312ab51798158296f678c70ff70d3f52b2c34b153f8ae81d7
  reading_scope: full_text
---

# 在 Google Drive 中查看 Slack 活动事件

博客介绍 Google Drive 与 Slack 集成新增活动事件功能：在 Drive 中可看到文件何时在 Slack 中被分享或在 Slack 中被评论。事件记录包含操作时间、操作者和发生位置，且仅对同时有权访问文档和相应 Slack 频道或团队的用户可见。此功能延续 2016 年公布的 Drive 与 Slack 集成（当时增加了在 Slack 中查看 Drive 活动通知的能力），需安装 Google Drive 集成应用；同时该集成为使用法语、西班牙语、德语或日语的 Slack 用户推出多语言支持。

**阅读价值：**帮助团队在 Drive 侧追踪文件在 Slack 中的分享与讨论情况，博客给出集成安装入口和活动日志的权限范围说明。

**证据与限制：**事件可见性取决于同时拥有文档和 Slack 频道访问权限；功能描述基于 2018 年发布公告，反映当时集成状态。

[原文](https://workspaceupdates.googleblog.com/2018/01/view-your-slack-activity-from-within.html)
