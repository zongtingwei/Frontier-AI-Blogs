---
article_id: 714c650387e9a353e4b6
source_content_hash: 5b2caf21b8ad62f8b377764c6311cff831c7eb6a8e19d7cb403c0cfc03a63df4
generated_at: '2026-11-16T12:56:27+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 5b2caf21b8ad62f8b377
source_anchor: we are increasing the default quota for the Calendar API v3 by a factor
  of ten
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:56:27+00:00'
  source_content_hash: 5b2caf21b8ad62f8b377764c6311cff831c7eb6a8e19d7cb403c0cfc03a63df4
  reading_scope: full_text
---

# Calendar API v3 默认配额提高十倍

官方报告称 Calendar API v3 默认配额提高十倍，达到每天 100 万次请求，使应用无需申请额外配额即可支持约十倍用户量。若需要更多免费配额，可在开发者控制台申请；报告还建议使用推送通知、增量同步、较大分页、指数退避等方式高效使用配额。

**阅读价值：**适用于扩大日历集成的请求容量，并通过事件推送和增量同步减少不必要的轮询与重复读取。

**证据与限制：**100 万次是报告所述默认每日配额；更高配额需申请，实际容量仍受配额审批和调用方式影响。

[原文](https://workspaceupdates.googleblog.com/2014/12/quota-for-calendar-api-v3-now-10-times.html)
