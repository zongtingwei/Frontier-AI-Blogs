---
article_id: 510ac2dfb43721b7345d
source_content_hash: b4e2a5e76f4eb58225b3a5669621520fe113b04efd3f62685e106b88f9c8b54a
generated_at: '2026-12-04T12:17:21+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: b4e2a5e76f4eb58225b3
source_anchor: the stop_details field on the response gives you a category
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:20+00:00'
  source_content_hash: b4e2a5e76f4eb58225b3a5669621520fe113b04efd3f62685e106b88f9c8b54a
  reading_scope: full_text
---

# 拒答响应现在会说明原因

博客介绍，Claude 拒绝请求时，响应中的 stop_details 字段会给出类别（cyber、bio 或 null）和人工可读的解释。应用可据此把不同类型的拒答导向合适的后续步骤，而不必向所有用户显示相同的“死胡同”。

**阅读价值：**开发者可依据拒答类别和解释设计分类路由、提示及后续处理流程。

**证据与限制：**博客仅说明响应字段及其用途，未提供集成示例或实际效果数据。

[原文](https://claude.com/changelog/refusal-stop-details)
