---
article_id: b2bc0ded55c788dd297c
source_content_hash: e5556ba00686d4a6a042832158cff57edd1a3bba36684653b8c03dfe129b5f2b
generated_at: '2026-11-16T11:27:13+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: e5556ba00686d4a6a042
source_anchor: the Profiles of up to 500,000 Google+ accounts were potentially affected.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:12+00:00'
  source_content_hash: e5556ba00686d4a6a042832158cff57edd1a3bba36684653b8c03dfe129b5f2b
  reading_scope: full_text
---

# Project Strobe 审查第三方数据访问，宣布关闭消费者版 Google+

博客介绍 Project Strobe 对第三方访问 Google 账号及 Android 数据的审查，并宣布关闭消费者版 Google+、逐项显示授权请求、限制 Gmail 数据用途，以及收紧 Android 通话记录、短信和联系人互动数据访问。官方称，2018年3月修复的 Google+ 漏洞可能影响最多50万个账号，最多438个应用可能使用过相关 API；未发现开发者知情或数据遭滥用的证据。

**阅读价值：**可作为第三方 API 权限治理案例，参考其逐项授权、按用途限制数据访问、安全评估和产品退出安排。

**证据与限制：**影响估计基于修复前两周日志，无法确认具体受影响用户；未发现滥用证据不等于证明没有滥用。漏洞限于部分静态可选资料字段，不涉及帖子、消息等其他数据；Android 权限限制存在例外，消费者版关闭与保留企业版均为当时安排。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/project-strobe)
