---
article_id: e205ffac9d9f156d0028
source_content_hash: cb9108a5cc3e5c709168fc342cf1bd4a0c3d088ee6a0a6f6d9c9577a5502b3c6
generated_at: '2026-12-16T03:46:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cb9108a5cc3e5c709168
source_anchor: The App Server is both the JSON-RPC protocol between the client and
  the server
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:46:16+00:00'
  source_content_hash: cb9108a5cc3e5c709168fc342cf1bd4a0c3d088ee6a0a6f6d9c9577a5502b3c6
  reading_scope: full_text
---

# OpenAI 博客介绍 Codex App Server：如何用 JSON-RPC 协议向各客户端暴露 Codex harness

博客介绍 Codex App Server 的起源、架构与协议：它是客户端与 Codex core 之间的双向 JSON-RPC API（默认经 stdio JSONL），由 stdio reader、消息处理器、线程管理器和核心线程组成。文章定义了 Item、Turn、Thread 三个会话原语及其生命周期事件（item/started、delta、completed 等），并说明 VS Code 扩展、Codex Web、CLI/TUI 等不同客户端如何基于该协议集成，以及与 MCP server 模式等其他集成方式的取舍。

**阅读价值：**帮助开发者在自有产品中嵌入 Codex：可了解 JSON-RPC 协议设计、会话原语语义、客户端绑定生成方法（TypeScript/JSON Schema），并据此选择 App Server、MCP、exec CLI 或 TypeScript SDK 等集成方式；将 Codex 用作代码审查、SRE agent 或编程助手时可参考其中的架构与最佳实践。

**证据与限制：**内容为 OpenAI 官方对自家产品的设计与集成建议，协议仍在演进中（TUI 重构为计划项）；文中未给出量化性能数据或第三方对比评测，集成体验和协议稳定性以官方仓库文档为准。

[原文](https://openai.com/index/unlocking-the-codex-harness)
