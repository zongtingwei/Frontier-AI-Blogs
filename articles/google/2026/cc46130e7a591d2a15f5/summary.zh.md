---
article_id: cc46130e7a591d2a15f5
source_content_hash: 1804ebbb862fb4bf5927822b9d28bebed480b7f6829d7a9a1fa8c0a792d7987e
generated_at: '2026-11-16T11:21:35+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1804ebbb862fb4bf5927
source_anchor: We also guarantee "at-least-once" delivery with automatic retries for
  up to 24 hours.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:35+00:00'
  source_content_hash: 1804ebbb862fb4bf5927822b9d28bebed480b7f6829d7a9a1fa8c0a792d7987e
  reading_scope: full_text
---

# Gemini API Webhooks：用完成通知替代长任务轮询

博客介绍 Gemini API 的事件驱动 Webhooks，在长任务完成时向服务器推送 HTTP POST 通知，减少 Deep Research、长视频生成和批量处理中的持续轮询。官方称实现遵循 Standard Webhooks 规范，通过签名、事件 ID 和时间戳支持幂等处理及防重放，并提供至少一次投递与最长 24 小时自动重试。配置可在项目层级使用 HMAC，也可按请求动态覆盖并使用 JWKS；文中给出批量任务示例。

**阅读价值：**可参考示例为长任务接入完成通知，并根据项目级与请求级配置选择回调路由，设计签名校验和重复事件处理流程。

**证据与限制：**至少一次投递意味着可能收到重复通知，不能等同于恰好一次处理；原文未给出通知延迟或失败率实测，24 小时重试也不是无限期重试承诺。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/event-driven-webhooks)
