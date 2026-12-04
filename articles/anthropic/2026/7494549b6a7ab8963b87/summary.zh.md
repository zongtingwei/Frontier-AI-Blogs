---
article_id: 7494549b6a7ab8963b87
source_content_hash: 8065d3ff7023b2a92efa0b65a8c58219ea12859b83a939c845eaa357303f585d
generated_at: '2026-12-04T12:17:31+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8065d3ff7023b2a92efa
source_anchor: and keep your prompt cache hits, so an agent gets new instructions
  without paying
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:31+00:00'
  source_content_hash: 8065d3ff7023b2a92efa0b65a8c58219ea12859b83a939c845eaa357303f585d
  reading_scope: full_text
---

# 会话中更新系统指令并保留提示缓存

博客介绍，长会话中可在用户轮次之后，于 messages 数组内发送 role 为 system 的消息，同时保留提示缓存命中。这样智能体能接收新指令，而无需付费重新处理整段对话。

**阅读价值：**开发者可在长任务中途调整智能体指令，并减少重复处理既有对话的缓存成本。

**证据与限制：**消息位置须遵守放置规则；当时仅支持 Claude Opus 4.8，以及 Claude API、Amazon Bedrock 上的 Claude 和 Google Cloud。

[原文](https://claude.com/changelog/mid-conversation-system-messages)
