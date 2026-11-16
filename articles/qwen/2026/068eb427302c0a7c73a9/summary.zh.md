---
article_id: 068eb427302c0a7c73a9
source_content_hash: 16a9fdda258be580b43139be560a339c34f09c96f303be06e9616c59fb281bc3
generated_at: '2026-11-16T08:43:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 16a9fdda258be580b431
source_anchor: improved agentic coding capability over Qwen3.6-Plus
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:15+00:00'
  source_content_hash: 16a9fdda258be580b43139be560a339c34f09c96f303be06e9616c59fb281bc3
  reading_scope: full_text
---

# Qwen3.6-Max-Preview 发布：代理编码、知识与指令跟随提升

博客介绍 Qwen3.6-Max-Preview，是 Qwen 团队继 Qwen3.6-Plus 之后下一个专有模型的早期预览版，通过阿里云 Model Studio API（模型名 qwen3.6-max-preview）和 Qwen Studio 提供。官方报告相比 Qwen3.6-Plus 的提升包括：代理编码类基准 SkillsBench +9.9、SciCode +6.3、NL2Repo +5.0、Terminal-Bench 2.0 +3.8，知识类 SuperGPQA +2.3、QwenChineseBench +5.3，指令跟随 ToolcallFormatIFBench +2.8；并称在 SWE-bench Pro、Terminal-Bench 2.0、SkillsBench、QwenClawBench、QwenWebBench、SciCode 六个编码基准上取得最高分。API 支持 preserve_thinking 特性，可保留前序轮次的思考内容，官方推荐用于代理任务；接口兼容 OpenAI 与 Anthropic 规范。

**阅读价值：**开发者可据此了解该预览版相对 Qwen3.6-Plus 的能力变化和适用场景（代理编码、多轮代理任务），并按博客中的示例代码通过兼容 OpenAI 规范的 API 或 Qwen Studio 直接调用测试。

**证据与限制：**所有分数为厂商自报评测结果，博客未提供第三方复核；模型处于早期预览阶段，官方明确表示仍在迭代中，后续版本可能有变化；API 当时标注为 coming soon，可用性以官方为准。

[原文](https://qwen.ai/blog?id=qwen3.6-max-preview)
