---
article_id: 15339ac98f020be4125e
source_content_hash: 217311fb03880a15e1290aae62f3e89d1be3af3d2ecd73003b9407f64e569434
generated_at: '2026-11-16T11:21:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 217311fb03880a15e129
source_anchor: Our evals show that combining MCP and Skills leads to a 96.3% pass
  rate on our eval set
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:34+00:00'
  source_content_hash: 217311fb03880a15e1290aae62f3e89d1be3af3d2ecd73003b9407f64e569434
  reading_scope: full_text
---

# Gemini API 文档 MCP 与开发技能组合的编码评测

博客介绍两种互补工具，用于缓解编码智能体因训练数据截止而生成过时 Gemini API 代码的问题：Docs MCP 连接当时最新的文档、SDK 和模型信息，Developer Skills 提供最佳实践、资源链接与 SDK 使用模式。官方报告，两者结合在其评测集上达到 96.3% 通过率，且相比普通提示，每个正确答案消耗的 token 减少 63%。

**阅读价值：**为维护 Gemini API 集成提供可参考的方法：同时向编码智能体提供更新后的技术资料和明确的实现规范，并用任务通过率与每个正确答案的 token 消耗评估效果。

**证据与限制：**结果来自官方自有评测集；原文未说明样本量、任务构成、模型配置或统计不确定性，不能推断所有代码库都会获得同等收益。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-docsmcp-agent-skills)
