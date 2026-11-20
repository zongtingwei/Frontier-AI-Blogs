---
article_id: 056cf0b58a3dbace6833
source_content_hash: b4ee2a941b7cfd26272ba784a1b03097c28201c6c207f15572dec06bcdb251d5
generated_at: '2026-11-20T00:36:55+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b4ee2a941b7cfd26272b
source_anchor: Tool Retrieval lets your agent keep its full tool library on standby
  and load parameter schemas only when the current task needs them.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-20T00:36:55+00:00'
  source_content_hash: b4ee2a941b7cfd26272ba784a1b03097c28201c6c207f15572dec06bcdb251d5
  reading_scope: full_text
---

# Gemini API 推出 Tool Retrieval：按需加载工具参数 schema

Gemini API 在 Interactions API 中以预览形式推出 Tool Retrieval。开发者为请求添加 `tool_search` 工具并对不想立即暴露的工具设置 `defer_loading: true`，模型只看到工具名称和描述，参数 schema 保留在上下文之外；需要时模型按名称请求，API 加载完整 schema 后在同一次请求内完成函数调用，各步骤记录在 `interaction.steps` 中。功能由服务端执行搜索、无需自建索引，兼容前缀缓存与远程 MCP 服务器，也支持以 `execution: "client"` 声明客户端自建的检索逻辑。计费无单独费用，开启后增加一小块固定输入 token，加载的 schema 按常规输入 token 计费。

**阅读价值：**帮助维护大量工具（数十至数百个）的 agent 开发者降低输入 token 开销、减少延迟并提升工具选择准确度；示例代码可直接参考服务端与客户端两种检索方式的实现。

**证据与限制：**博客介绍的功能当时处于预览阶段，仅支持 Gemini 3.6 及之后模型（含 Gemini 4 系列）的 Interactions API；token 节省效果取决于实际被加载的 schema 比例，官方建议按自身流量实测。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-tool-retrieval)
