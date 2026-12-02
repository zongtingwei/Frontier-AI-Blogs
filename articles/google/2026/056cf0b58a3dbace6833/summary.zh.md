---
article_id: 056cf0b58a3dbace6833
source_content_hash: 4b3b7266496008415e8828c79913d0f0b20a2ed9fab054677af9fe7c014be93d
generated_at: '2026-12-02T01:35:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4b3b7266496008415e88
source_anchor: Tool Retrieval lets your agent keep its full tool library on standby
  and load parameter schemas only when the current task needs them.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:35:17+00:00'
  source_content_hash: 4b3b7266496008415e8828c79913d0f0b20a2ed9fab054677af9fe7c014be93d
  reading_scope: full_text
---

# Gemini API 推出 Tool Retrieval 预览：按需加载工具参数模式

博客介绍 Gemini API 在 Interactions API 中以预览形式推出 Tool Retrieval。开发者添加 `tool_search` 工具并对工具设置 `defer_loading: true` 后，模型只看到延迟加载工具的名称和描述，参数模式在需要时由服务端在同一请求内加载，从而减少输入 token、延迟并提升工具选择准确性。功能支持服务端搜索（无需自建索引）、客户端自管检索，兼容前缀缓存和远程 MCP 服务器，适用于 Gemini 3.6 及以后模型（含所有 Gemini 4 模型），无单独收费。

**阅读价值：**适合为连接大量工具（数十至上百个）的 agent 降低 token 成本和延迟；博客给出 Python 代码示例和 interaction.steps 调试结构，可直接用于实现服务端或客户端按需工具加载，并将高频工具保持加载、长尾工具延迟。

**证据与限制：**功能当时处于预览阶段，仅限 Interactions API；延迟加载的模式一旦加载即按输入 token 计入后续对话，节省效果取决于实际工具库大小和使用模式，博客建议用自身流量实测。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval)
