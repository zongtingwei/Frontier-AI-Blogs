---
article_id: 056cf0b58a3dbace6833
source_content_hash: f47bae176d6b2896178d7318d8e4ee3d74ea32d7ae7d07c2bb83ee2fb8c0b73d
generated_at: '2026-12-03T01:52:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f47bae176d6b2896178d
source_anchor: sending every full parameter schema on every request adds up fast
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:52:58+00:00'
  source_content_hash: f47bae176d6b2896178d7318d8e4ee3d74ea32d7ae7d07c2bb83ee2fb8c0b73d
  reading_scope: full_text
---

# Gemini API 推出 Tool Retrieval 工具按需加载（预览）

博客介绍 Gemini API 在 Interactions API 中以预览形式推出 Tool Retrieval。为工具设置 defer_loading: true 并添加 tool_search 工具后，参数模式不再进入上下文，模型仅凭名称和描述在需要时按名调用，API 在同一请求内加载完整模式并完成函数调用，搜索、加载、调用三步均记录在 interaction.steps 中。该功能支持服务器端搜索（无需自建索引）、客户端自管检索，以及远程 MCP 服务器的按需加载，并与前缀缓存兼容。

**阅读价值：**帮助连接大量工具（数十到数百个）的 agent 减少输入 token、降低延迟并提升工具选择准确度；官方称无单独收费，模式按标准输入 token 计费，加载的模式与预先声明的工具计费相同，开发者应按自身流量评估。

**证据与限制：**该功能处于预览阶段，仅适用于 Interactions API，需 Gemini 3.6 及更新模型（含官方报告中的所有 Gemini 4 模型）；节省效果取决于未加载模式与已加载模式的比例，博客建议用户自行测量；文中示例代码为当时文档内容。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval)
