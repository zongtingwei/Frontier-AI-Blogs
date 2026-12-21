---
article_id: ed98251ab05d389802e7
source_content_hash: 19440f6f8ba3fff916c1f71bf00fb5e54853d8d593fcb08a027b56e419b0dd4c
generated_at: '2026-12-21T01:47:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 19440f6f8ba3fff916c1
source_anchor: model outputs now reliably adhere to developer-supplied JSON Schemas
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-21T01:47:49+00:00'
  source_content_hash: 19440f6f8ba3fff916c1f71bf00fb5e54853d8d593fcb08a027b56e419b0dd4c
  reading_scope: full_text
---

# OpenAI API Structured Outputs：模型输出严格遵循开发者提供的 JSON Schema

博客介绍 Structured Outputs 功能，确保模型输出与开发者提供的 JSON Schema 完全匹配。通过两种方式启用：在函数定义中设置 strict: true（适用于支持工具调用的模型，如 gpt-4-0613 及之后版本），或通过 response_format 参数的 json_schema 选项（适用于 gpt-4o-2024-08-06 和 gpt-4o-mini）。底层采用约束解码：将 JSON Schema 转换为上下文无关文法（CFG），采样时动态屏蔽无效 token，配合模型训练使 gpt-4o-2024-08-06 在复杂 JSON Schema 遵循评测中达到 100%（对比 gpt-4-0613 低于 40%）。Python 和 Node SDK 提供原生支持（Pydantic/Zod），并新增 refusal 字段用于检测模型拒绝 unsafe 请求的情况。

**阅读价值：**开发者可用它可靠地从非结构化输入提取结构化数据（如从会议记录提取待办、截止日期）、构建 function calling 工作流、按用户意图动态生成 UI、将最终答案与推理过程分离。了解 CFG 约束解码的原理有助于理解首请求延迟（典型 schema 处理低于 10 秒，复杂 schema 可达一分钟）与缓存机制。

**证据与限制：**博客介绍的当时功能状态，不代表今天仍可用。仅支持 JSON Schema 子集；不兼容并行函数调用（需设 parallel_tool_call​s: false）；不防止 JSON 值内容层面的错误（如数学步骤出错）；生成到达 max_tokens 或模型拒绝请求时会不匹配 schema；100% 可靠性来自 OpenAI 自有 evals 而非第三方评测；提供的 JSON Schema 不符合 Zero Data Retention（ZDR）资格。

[原文](https://openai.com/index/introducing-structured-outputs-in-the-api)
