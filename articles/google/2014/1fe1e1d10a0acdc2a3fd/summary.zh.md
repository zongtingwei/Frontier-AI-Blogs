---
article_id: 1fe1e1d10a0acdc2a3fd
source_content_hash: 95f444311d488cb5fac5de47e95b08dab32ece7550adeda6bc379ee7db927687
generated_at: '2026-12-17T05:37:22+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 95f444311d488cb5fac5
source_anchor: Any service dependent on the Calendar GData API
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:21+00:00'
  source_content_hash: 95f444311d488cb5fac5de47e95b08dab32ece7550adeda6bc379ee7db927687
  reading_scope: full_text
---

# Calendar GData API 与 Google Calendar Connectors 的停用安排

博客说明，Calendar GData API v1、v2 在 2011 年 11 月 API v3 推出时已宣布弃用，当时计划于 2014 年 11 月 17 日关闭。依赖旧接口的服务，包括 Google Calendar Connectors（GCC），将无法按预期工作；GCC 用户应改用 Calendar Interop，或自行构建与 API v3 同步的连接器。

**阅读价值：**为 GCC 和旧接口用户列出关闭期限及两类替代路径，可用于确定迁移对象和开发方案。

**证据与限制：**公告未提供 Calendar Interop 配置步骤、自定义连接器实现细节、兼容性清单或关闭执行结果。

[原文](https://workspaceupdates.googleblog.com/2014/06/calendar-gdata-api-google-calendar.html)
