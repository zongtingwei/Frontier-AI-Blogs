---
article_id: 5ae8c9068732a684e0c8
source_content_hash: f4d3289b5284b1424b6851693c1b1a48a01e50e793a07c829d97cb00bf4989c8
generated_at: '2026-12-04T12:17:36+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f4d3289b5284b1424b68
source_anchor: It also reports how many tokens missed the cache, so finding
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:36+00:00'
  source_content_hash: f4d3289b5284b1424b6851693c1b1a48a01e50e793a07c829d97cb00bf4989c8
  reading_scope: full_text
---

# 缓存诊断解释提示缓存未命中的原因

博客介绍，当时可在 Messages 请求中传入 diagnostics.previous_message_id，API 会返回 cache_miss_reason，指出相对上一轮是模型、系统提示、工具还是消息发生了变化，并报告未命中缓存的 token 数量。该功能处于公开测试阶段，需要发送 cache-diagnosis-2026-04-07 请求头。

**阅读价值：**可用于定位长提示中的缓存失效来源，并结合未命中 token 数量排查缓存配置和请求变化，减少盲目检查。

**证据与限制：**当时仍为公开测试功能；博客只说明诊断信息，未给出缓存命中率提升或成本节省的实测结果。

[原文](https://claude.com/changelog/cache-diagnostics-beta)
