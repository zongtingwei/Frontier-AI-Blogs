---
article_id: daa4a0187420152cda39
source_content_hash: fd9e1a3675d660252fb4cb9d046c4464b438771a9847922fa20681d15d321310
source_summary_hash: 84c942536dfbd808a79df1cff2cd888531e8f06b0a6f45af170849ab8307b830
generated_at: '2026-11-16T12:47:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: pretrained on over 20 trillion tokens and further post-trained with
  curated Supervised Fine-Tuning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:09+00:00'
  input_hash: a37af187b1c1140578aa891512cad70940a7542c97bc599e960583f9d9223ca7
---

# Qwen2.5-Max: Exploring Large-scale MoE Model Intelligence

The blog introduces Qwen2.5-Max, a large-scale MoE model reportedly pretrained on over 20 trillion tokens and post-trained with SFT and RLHF, available at the time via Alibaba Cloud API and Qwen Chat. Official evaluations show its instruct model outperforming DeepSeek V3 on Arena-Hard, LiveBench, LiveCodeBench, and GPQA-Diamond, with competitive results on MMLU-Pro; base model comparisons include DeepSeek V3, Llama-3.1-405B, and Qwen2.5-72B.

## Practical use

Useful for understanding the model's performance positioning at the time, its API version (qwen-max-2025-01-25), OpenAI-compatible calling conventions, and Python example code.

## Evidence and limitations

Comparison results are self-reported benchmark charts without concrete scores in the text; architectural details such as parameter counts are not disclosed; the citation refers to the Qwen2.5 technical report, and this blog itself contains no detailed technical explanation.

[Source](https://qwenlm.github.io/blog/qwen2.5-max)
