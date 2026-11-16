---
article_id: 380631352b9e2cac6f0b
source_content_hash: b18a0b8f0efa74a7915fa718e05e11d567c100ae61daffa27ee1e906d2698364
generated_at: '2026-11-16T12:47:16+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: b18a0b8f0efa74a7915f
source_anchor: the dataset for Qwen3 has been significantly expanded compared to Qwen2.5
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:15+00:00'
  source_content_hash: b18a0b8f0efa74a7915fa718e05e11d567c100ae61daffa27ee1e906d2698364
  reading_scope: full_text
---

# Qwen3 发布：混合思考模式与 119 语言支持

博客发布 Qwen3 系列，旗舰 Qwen3-235B-A22B（235B 总参数、22B 激活）在编码、数学等基准上官方称可与 DeepSeek-R1、o1、o3-mini、Grok-3、Gemini-2.5-Pro 相比；两个 MoE 模型和六个 dense 模型（0.6B 到 32B）以 Apache 2.0 开放权重。核心特性包括思考/非思考混合模式及思考预算控制、119 种语言方言支持、改进的 MCP 与工具调用。预训练使用约 36 万亿 tokens、三阶段流程；后训练采用长 CoT 冷启动、推理 RL、模式融合、通用 RL 四阶段。

**阅读价值：**提供在 transformers、SGLang、vLLM、Ollama 等框架中部署 Qwen3 的具体代码与配置，/think 与 /no_think 软开关及 Qwen-Agent 示例可直接用于构建工具调用应用；三阶段预训练与四阶段后训练流程可作为训练方法参考。

**证据与限制：**与闭源模型的对比为官方自报的基准结果；模型能力随任务类型而异，实际效果需自行验证；119 语言的支持程度未逐一说明。

[原文](https://qwenlm.github.io/blog/qwen3)
