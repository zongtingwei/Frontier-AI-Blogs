---
article_id: bde495f576b9caa42036
source_content_hash: b2bb05438fe30d86cf77c5faed2dd4158bdd0e100c1e498902c75d7f94fd4663
generated_at: '2026-11-16T11:22:57+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b2bb05438fe30d86cf77
source_anchor: Interactions API offers a single RESTful endpoint (/interactions) for
  interacting with models and specialized agents.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:57+00:00'
  source_content_hash: b2bb05438fe30d86cf77c5faed2dd4158bdd0e100c1e498902c75d7f94fd4663
  reading_scope: full_text
---

# Interactions API 统一模型与智能体调用接口

博客介绍当时进入公开测试的 Interactions API，以单一 /interactions 端点调用 Gemini 模型和预览版 Deep Research 智能体。它提供可选服务端历史状态管理、消息与思考及工具结果交错的数据结构、长任务后台执行，以及远程 MCP 工具支持。官方称 ADK 和 A2A 已支持该接口，自定义智能体接入及 Vertex AI 支持仍在计划中；标准生产负载当时仍推荐使用持续维护的 generateContent。

**阅读价值：**适合评估研究智能体和复杂工具调用应用的接口设计，尤其是服务端保存会话历史、调试交错事件及避免长任务持续占用客户端连接。

**证据与限制：**公开测试接口可能出现破坏性变更，且仅支持 generateContent 的大部分功能；增加缓存命中从而降低成本只是可能收益，原文未提供成本对比，计划中的能力不能视为已发布。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/interactions-api)
