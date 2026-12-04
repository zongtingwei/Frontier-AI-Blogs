---
article_id: d3835bdb74f1f75568c3
source_content_hash: cec59675c8abce415a3144aa2a26e376fc67a68b21a3d3eda633b7055af99963
generated_at: '2026-12-04T12:16:40+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: cec59675c8abce415a31
source_anchor: the API returns a signed compaction block that summarizes the messages
  you sent
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:40+00:00'
  source_content_hash: cec59675c8abce415a3144aa2a26e376fc67a68b21a3d3eda633b7055af99963
  reading_scope: full_text
---

# Claude API 支持按需压缩会话摘要

博客介绍，当时应用可通过顶层 `compaction` 参数主动触发会话摘要，不必等到触及上限；API 返回已签名的 compaction 块，后续请求可将其置于首位，替代被摘要的消息。请求可在后台运行，也能在摘要后逐字保留近期对话；该功能当时在 Claude API 的部分模型上处于 beta，需使用 `compact-2026-09-04` 请求头。

**阅读价值：**适合由应用按业务节奏控制长会话上下文，并在压缩旧消息的同时保留近期对话原文。

**证据与限制：**仅适用于当时 beta 支持的部分模型，并要求专用请求头；博客未提供摘要质量、成本或延迟数据。

[原文](https://claude.com/changelog/compaction-on-demand)
