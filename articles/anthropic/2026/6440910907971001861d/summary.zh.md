---
article_id: 6440910907971001861d
source_content_hash: 97c0b8e26e0ddb8b1b3cc122e4c5eb4ea6c71528a86e04925c1f32753d67759a
generated_at: '2026-12-04T12:17:08+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 97c0b8e26e0ddb8b1b3c
source_anchor: You can add or remove tools from one turn to the next
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:08+00:00'
  source_content_hash: 97c0b8e26e0ddb8b1b3cc122e4c5eb4ea6c71528a86e04925c1f32753d67759a
  reading_scope: full_text
---

# 对话中增删工具并保留提示缓存

博客介绍，对话的工具列表无需再固定，可在相邻轮次之间添加或移除工具，同时保持提示缓存不变。这样，智能体可在任务需要时接入工具，并继续保留缓存带来的节省；请求需携带 mid-conversation-tool-changes-2026-07-01 头。

**阅读价值：**适合按任务动态调整智能体工具集的开发者，在改变工具列表时避免失去已有提示缓存。

**证据与限制：**该能力当时在 Claude Fable 5、Claude Mythos 5、Claude Opus 5 和 Claude Opus 4.8 上测试，未说明其他模型支持情况，也未量化实际成本节省。

[原文](https://claude.com/changelog/mid-conversation-tool-changes-beta)
