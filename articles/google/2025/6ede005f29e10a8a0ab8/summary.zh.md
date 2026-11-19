---
article_id: 6ede005f29e10a8a0ab8
source_content_hash: a6cad45fe149911bdd1bc2260e3e6971a3d9fbd05f1787497ab7ce5f29c955e4
generated_at: '2026-11-19T05:50:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a6cad45fe149911bdd1b
source_anchor: 'turn a model’s thinking

  on or off'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:50:45+00:00'
  source_content_hash: a6cad45fe149911bdd1bc2260e3e6971a3d9fbd05f1787497ab7ce5f29c955e4
  reading_scope: full_text
---

# Gemini 2.5 Flash Preview 模型卡（2025年6月6日更新）：混合推理与评测结果

报告介绍 Gemini 2.5 Flash Preview（含 04-17 与 05-20 两个版本），是 Google 首个完全混合推理模型，开发者可开关思考（thinking）并设置思考预算以权衡质量、成本与延迟。模型基于 Gemini 2.0/1.5 的稀疏 MoE Transformer 架构，输入支持文本、图像、音频和视频，上下文窗口 1M token，输出 64K token，训练使用 TPU、JAX 和 ML Pathways。评测以 pass@1 为主，部分基准为多次尝试。2025年5月结果显示：GPQA diamond 82.8%、AIME 2025 72.0%、LiveCodeBench v5 63.9%、SWE-Bench Verified 60.4%、MMMU 79.7%、MRCR v2 128k 74%（1M pointwise 32%）、FACTS Grounding 85.3%。安全评测以相对 Gemini 2.0 Flash 的百分比变化表示：文本到文本安全为 +8.7%（非严重违规，原文标注为改进，按符号约定正值代表违规率上升），指令跟随 +33.5%，语气 +12.7%；人工审查确认多数变化为误报或非严重内容。模型经人工与自动化红队测试、保证评测及 Frontier Safety Framework 测试，Flash 未单独测试而是依据更强大的 2.5 Pro 评测推断其不太可能达到关键能力级别。

**阅读价值：**为使用 Gemini 2.5 Flash Preview 的开发者提供模型能力边界、混合推理与思考预算机制说明、跨模型基准对比（含 OpenAI o4-mini、Claude 3.7 Sonnet、Grok 3、DeepSeek R1）及安全治理流程参考，可用于选型与风险评估。

**证据与限制：**评测分数截至2025年5月，与此前模型卡因基准更新不可直接比较；非 Gemini 模型分数多为厂商自报，SWE-bench Verified 使用不同 scaffolding，跨模型结果可比性有限。模型存在幻觉、因果理解与复杂逻辑推理限制，思考预算遵从性可能不一致，知识截止日期为2025年1月；这是 Preview 模型卡，非正式发布后的技术报告。

[原文](https://web.archive.org/web/20250614173040id_/https://storage.googleapis.com/model-cards/documents/gemini-2.5-flash-preview.pdf)
