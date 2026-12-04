---
article_id: f33a077550d34a95268b
source_content_hash: e28c1db7bf7ee3e846ed8c6b0119059b550bd28fce7c5afe693f5334680216ba
generated_at: '2026-12-04T12:15:41+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: e28c1db7bf7ee3e846ed
source_anchor: Long agent conversations and requests with many images or documents
  are less likely
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:40+00:00'
  source_content_hash: e28c1db7bf7ee3e846ed8c6b0119059b550bd28fce7c5afe693f5334680216ba
  reading_scope: full_text
---

# Messages API 请求大小上限提高至 128 MB

博客介绍，在原生 Claude API 上，Messages API 和 Token Counting API 的请求上限当时由 32 MB 提至 128 MB。较长的智能体对话以及包含大量图片或文档的请求，因此较少需要先裁剪内容；超过上限会返回 413 request_too_large 错误。

**阅读价值：**开发者在处理长对话、多图或多文档请求时，可按 128 MB 上限设计请求，并针对 413 错误实现超限处理。

**证据与限制：**该上限仅适用于原生 Claude API。其他平台保留原有限制，其中 Amazon Bedrock 为 20 MB，Microsoft Foundry 为 32 MB。

[原文](https://claude.com/changelog/messages-128mb)
