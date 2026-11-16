---
article_id: daa4a0187420152cda39
source_content_hash: fd9e1a3675d660252fb4cb9d046c4464b438771a9847922fa20681d15d321310
generated_at: '2026-11-16T12:47:08+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: fd9e1a3675d660252fb4
source_anchor: pretrained on over 20 trillion tokens and further post-trained with
  curated Supervised Fine-Tuning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:07+00:00'
  source_content_hash: fd9e1a3675d660252fb4cb9d046c4464b438771a9847922fa20681d15d321310
  reading_scope: full_text
---

# Qwen2.5-Max：大规模 MoE 模型发布

博客介绍大规模 MoE 模型 Qwen2.5-Max，称其在超过 20 万亿 token 上预训练，并经 SFT 与 RLHF 后训练，当时通过阿里云 API 和 Qwen Chat 提供。官方评测显示其指令模型在 Arena-Hard、LiveBench、LiveCodeBench、GPQA-Diamond 上超过 DeepSeek V3，在 MMLU-Pro 上具竞争力；基座模型对比了 DeepSeek V3、Llama-3.1-405B 和 Qwen2.5-72B。

**阅读价值：**可了解该模型当时的性能定位、API 版本号（qwen-max-2025-01-25）及 OpenAI 兼容的调用方式与 Python 示例代码。

**证据与限制：**对比结果为官方自报基准图示，文章未列出具体分数；专有模型参数规模等架构细节未披露；引用的是 Qwen2.5 技术报告，本博客本身无详细技术说明。

[原文](https://qwenlm.github.io/blog/qwen2.5-max)
