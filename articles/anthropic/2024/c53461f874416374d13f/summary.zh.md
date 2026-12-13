---
article_id: c53461f874416374d13f
source_content_hash: 91ff13125ea8dbaab9927838b2d2a02960cb9c7b64a30dacb4916944caa511a0
generated_at: '2026-12-13T12:38:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 91ff13125ea8dbaab992
source_anchor: send batches of up to 10,000 queries per batch. Each batch is processed
  in less than 24 hours and costs 50% less
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:04+00:00'
  source_content_hash: 91ff13125ea8dbaab9927838b2d2a02960cb9c7b64a30dacb4916944caa511a0
  reading_scope: full_text
---

# Claude Message Batches API 介绍：异步批量处理

博客介绍 Anthropic 推出的 Message Batches API，可异步提交最多 10,000 条查询，24 小时内完成处理，输入和输出 token 均享受 50% 折扣。该功能当时以公测形式支持 Claude 3.5 Sonnet、Claude 3 Opus 和 Claude 3 Haiku，并提供更高的速率限制。博客还给出当时的批量定价表，并引用 Quora 用其做摘要和高亮提取的案例。

**阅读价值：**帮助开发者评估用批量 API 处理非实时任务（如数据集分析、文档库处理、翻译）的成本和吞吐方案，定价表可用于成本估算。

**证据与限制：**价格、支持模型和平台可用性均为 2024 年 12 月博客发布时的信息，公测阶段功能可能随时间调整，实际使用需查阅最新官方文档。

[原文](https://claude.com/resources/articles/message-batches-api)
