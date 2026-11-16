---
article_id: 8ead793e2c08cbca87b5
source_content_hash: 340389918b72a3e7dffce172dbb4bd37d7f2c5ac47e1960aca2afbe6c9a09e0e
generated_at: '2026-11-16T11:21:53+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 340389918b72a3e7dffc
source_anchor: the API now preserves the same order as the ordering of keys in the
  schema.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:53+00:00'
  source_content_hash: 340389918b72a3e7dffce172dbb4bd37d7f2c5ac47e1960aca2afbe6c9a09e0e
  reading_scope: full_text
---

# Gemini API 扩展结构化输出的 JSON Schema 支持与字段排序

博客宣布为当时所有积极维护的 Gemini 模型扩展 JSON Schema 支持，使 Pydantic 和 Zod 可直接配合 API 使用，并新增联合类型、递归引用、数值上下界、空值及元组式数组等支持。Gemini 2.5 及后续模型还按 schema 的键顺序输出字段，这一行为同样适用于 OpenAI 兼容 API；合作伙伴案例涉及品牌属性提取及多阶段模型流水线中的助手配置自动化。

**阅读价值：**为数据提取、数据库填充及多智能体之间的结构化数据传递提供接口设计参考，并展示使用 Pydantic 定义和校验输出的示例。

**证据与限制：**格式符合 schema 不等于内容事实正确；原文未提供全面的 JSON Schema 兼容性测试，合作伙伴关于可靠性与成本收益的描述也没有量化对照结果。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-structured-outputs)
