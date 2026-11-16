---
article_id: 17c63c408bfbe70619e9
source_content_hash: d2689b173236a32d97035a2f02ee71a6040607941c9b0a6b94c481314f04150f
generated_at: '2026-11-16T12:48:00+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d2689b173236a32d9703
source_anchor: Priced at just $0.25/1M input tokens and $1.50/1M output tokens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:00+00:00'
  source_content_hash: d2689b173236a32d97035a2f02ee71a6040607941c9b0a6b94c481314f04150f
  reading_scope: full_text
---

# Gemini 3.1 Flash-Lite：面向大规模场景的高性价比模型

博客介绍 Gemini 3.1 Flash-Lite，定位为 Gemini 3 系列中最快、成本最低的模型，定价为输入 $0.25/百万 token、输出 $1.50/百万 token。据 Artificial Analysis 基准，相比 2.5 Flash 首个答案 token 速度快 2.5 倍、输出速度提升 45%，质量相近或更好；Arena.ai Elo 得分 1432，GPQA Diamond 86.9%、MMMU Pro 76.8%。当时以预览形式通过 Gemini API（AI Studio）和 Vertex AI 提供，标准支持 thinking levels，适用于高频翻译、内容审核及界面生成等场景。

**阅读价值：**帮助开发者评估轻量模型在高速、低成本大批量任务（翻译、审核、仪表盘生成）中的选型依据，并给出定价与基准数字供成本测算参考。

**证据与限制：**性能数字来自 Artificial Analysis、Arena.ai 等第三方基准及厂商自报；模型当时处于预览阶段，实际效果与定价可能随正式发布调整。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-flash-lite)
