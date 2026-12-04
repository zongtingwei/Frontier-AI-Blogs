---
article_id: 5b3eedeff723719e2c9a
source_content_hash: 902deba93d8a72781616f39e1d0d7fe396cfa1098b7a5a99a9d694674f00e74e
generated_at: '2026-12-04T12:17:08+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 902deba93d8a72781616
source_anchor: Cache reads on Claude Sonnet 5.5 now cost $0.10 per
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:07+00:00'
  source_content_hash: 902deba93d8a72781616f39e1d0d7fe396cfa1098b7a5a99a9d694674f00e74e
  reading_scope: full_text
---

# Claude Sonnet 5.5 缓存读取价格减半

博客介绍，Claude Sonnet 5.5 的缓存读取价格当时由每百万 token 0.20 美元降至0.10美元。由于长代理对话每轮都会读取缓存，官方估算该模型在多数代理式工作中的运行成本约降低20%。

**阅读价值：**可据此重算使用长上下文缓存的代理任务成本，并区分缓存读取降价对总体预算的影响。

**证据与限制：**降价仅涉及 Sonnet 5.5 的缓存读取，不代表其他 token 或模型价格同步变化；约20%是官方对多数代理式工作的概括估算，实际节省取决于缓存读取占比。

[原文](https://claude.com/changelog/sonnet-5-5-cache-read-price-cut)
