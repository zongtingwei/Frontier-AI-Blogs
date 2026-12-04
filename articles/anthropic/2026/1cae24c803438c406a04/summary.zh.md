---
article_id: 1cae24c803438c406a04
source_content_hash: 5e3553bcbc87903f485b4000a17bff740a3278157ff1d85bb7792ed097e6486a
generated_at: '2026-12-04T12:16:32+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5e3553bcbc87903f485b
source_anchor: compares consecutive requests and finds where the prompt prefix diverged
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:31+00:00'
  source_content_hash: 5e3553bcbc87903f485b4000a17bff740a3278157ff1d85bb7792ed097e6486a
  reading_scope: full_text
---

# Claude API 缓存诊断结束测试

博客介绍，Claude API 的 Cache diagnostics 当时已结束 beta。它比较连续请求并定位提示词前缀开始分叉的位置，帮助解释缓存未命中的原因，而不必猜测长提示词中发生了什么变化。

**阅读价值：**在 Messages 请求中加入 `diagnostics` 对象即可启用，可用于排查长提示词的缓存命中问题。

**证据与限制：**必须每轮都发送该对象，首轮将 `previous_message_id` 设为 `null`，因为只有包含该对象的请求才保存指纹。响应始终包含该字段；请求未包含对象时字段为 `null`。

[原文](https://claude.com/changelog/cache-diagnostics-out-of-beta)
