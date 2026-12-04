---
article_id: b5da3cadd132af88464a
source_content_hash: c0be08795211d65373cb37847afe5003515e6a1a6a3ceb0da1980f9e28bd0aa5
generated_at: '2026-12-04T12:17:07+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: c0be08795211d65373cb
source_anchor: the API retries a declined request on the fallback model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:07+00:00'
  source_content_hash: c0be08795211d65373cb37847afe5003515e6a1a6a3ceb0da1980f9e28bd0aa5
  reading_scope: full_text
---

# API 可按拒绝类别自动选择回退模型

将 fallbacks 设为 default 后，API 会在请求被拒绝时，使用官方针对该拒绝类别推荐的回退模型重试，无需调用方自行选择模型或编写重试逻辑。若某类别没有推荐回退模型，则维持拒绝结果，不再重试。

**阅读价值：**可简化按拒绝原因处理模型回退的服务端流程，减少客户端模型映射和重试代码。

**证据与限制：**服务端回退当时处于测试阶段，该模式需要 server-side-fallback-2026-07-01 请求头；博客未列出拒绝类别、推荐模型或重试成功条件。

[原文](https://claude.com/changelog/fallbacks-default-mode)
