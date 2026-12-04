---
article_id: 9d6e77a7b0534579353a
source_content_hash: 6e57ac220acaf84d2fb64056be8c3699866b8efe2b56248e00fa4289dc847115
generated_at: '2026-12-04T12:17:24+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 6e57ac220acaf84d2fb6
source_anchor: which tells you how many of the billed output tokens were
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:24+00:00'
  source_content_hash: 6e57ac220acaf84d2fb64056be8c3699866b8efe2b56248e00fa4289dc847115
  reading_scope: full_text
---

# 查看输出 token 中有多少用于思考

博客介绍，Messages API 响应包含 usage.output_tokens_details.thinking_tokens，用于说明计费输出 token 中有多少属于思考 token。开发者可据此查看真实流量中的思考成本并调整预算；使用流式传输时，该明细仅在最后的 message_delta 事件中到达。

**阅读价值：**便于按真实 API 流量核算思考 token 的计费占比，并据此进行预算调整。

**证据与限制：**博客仅说明用量字段及流式返回时机，未提供预算优化方法或节省成本的效果数据。

[原文](https://claude.com/changelog/thinking-tokens-in-usage)
