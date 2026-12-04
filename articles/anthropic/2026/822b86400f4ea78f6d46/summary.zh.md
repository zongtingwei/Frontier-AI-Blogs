---
article_id: 822b86400f4ea78f6d46
source_content_hash: e88e8fa0399c3cd0b17f0027952920fd29dbb77cf20c0c92d500ebf3f5d2110b
generated_at: '2026-12-04T12:16:11+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: e88e8fa0399c3cd0b17f
source_anchor: The Claude API now enforces ramp limits, which cap how fast
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:10+00:00'
  source_content_hash: e88e8fa0399c3cd0b17f0027952920fd29dbb77cf20c0c92d500ebf3f5d2110b
  reading_scope: full_text
---

# Claude API 新增用量增长速率限制

博客介绍，Claude API 当时开始执行 ramp limits，限制单个模型用量增长的速度，并向各组织逐步推出；它独立于 rate limits，缓存读取不计入，Message Batches API 不受其约束。流量骤增后，即使未超过速率限制，Messages API 请求也可能返回 429 rate_limit_error，并在 error.details.error_code 中标记 ramp_limit_exceeded。

**阅读价值：**开发者可据此区分两类限流，按 retry-after 指定秒数等待，在请求可成功的水平保持流量稳定，再逐步提高流量。

**证据与限制：**功能当时仍在分组织推出，博客未给出各模型的增长阈值、计算公式或具体额度，不能据此预测触发时间。

[原文](https://claude.com/changelog/claude-api-adds-ramp-limits)
