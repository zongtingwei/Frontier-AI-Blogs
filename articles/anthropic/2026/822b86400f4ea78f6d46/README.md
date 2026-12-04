# Claude API 新增用量增长速率限制

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-10

博客介绍，Claude API 当时开始执行 ramp limits，限制单个模型用量增长的速度，并向各组织逐步推出；它独立于 rate limits，缓存读取不计入，Message Batches API 不受其约束。流量骤增后，即使未超过速率限制，Messages API 请求也可能返回 429 rate_limit_error，并在 error.details.error_code 中标记 ramp_limit_exceeded。

### 用途

开发者可据此区分两类限流，按 retry-after 指定秒数等待，在请求可成功的水平保持流量稳定，再逐步提高流量。

### 证据与限制

功能当时仍在分组织推出，博客未给出各模型的增长阈值、计算公式或具体额度，不能据此预测触发时间。

[原文](https://claude.com/changelog/claude-api-adds-ramp-limits)
