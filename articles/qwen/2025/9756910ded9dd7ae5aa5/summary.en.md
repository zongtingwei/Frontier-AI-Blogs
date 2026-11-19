---
article_id: 9756910ded9dd7ae5aa5
source_content_hash: f21e6a41cffcad5816f332e6709cf6a9af65bd385c225526677c8b5346d91352
source_summary_hash: 26b1aa1eb288599bf8fad78f126712264c00a50cff25716d5b82de54dae3594a
generated_at: '2026-11-19T05:33:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Both variants are available in three sizes (0.6B, 4B, and 8B parameters)
  and support up to 119 languages
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:21+00:00'
  input_hash: 08f8b91e95eceff173ea8602f0d57eae52252bf2a9cdfd7f9887b34955a3a3ce
---

# Qwen3Guard Technical Report: Three-Tier Classification and Streaming Real-Time Content Safety Moderation Models

The Qwen3Guard technical report introduces a family of multilingual safety guardrail models with two variants: Generative Qwen3Guard reframes safety classification as an instruction-following task outputting Safe/Controversial/Unsafe verdicts plus harm categories, and Stream Qwen3Guard adds a token-level classification head on Qwen3 for real-time monitoring during streaming generation. Both come in 0.6B, 4B, and 8B sizes and support up to 119 languages, trained on over 1.19 million positive and negative samples via keyword-guided synthesis, paired samples, multi-model voting auto-labeling (F1 above 0.9 on human-verified sets), cross-partition voting for Controversial labels, and Qwen3-32B distillation denoising. The authors report state-of-the-art F1 on 8 of 14 public English benchmarks, a 0.6B model matching guards over 10x larger, Stream lagging Gen by ~2 F1 points on average with ~86% of detections matching the first human-labeled unsafe sentence, plus applications as a Safety RL reward (Qwen3-4B safety on WildGuard rising from ~60 to over 97 without over-refusal) and within the CARE framework for real-time intervention (non-thinking safety score from 47.5 to 85.7); released under Apache 2.0.

## Practical use

Useful for understanding streaming safety model architecture (token-level classification head, Controversial label construction, rollout+LLM judge token-level labeling) and Safety RL reward design with safety-helpfulness tradeoff experiments; the benchmark comparison tables serve as a reference for choosing guard models and building evaluations.

## Evidence and limitations

All performance figures are author-reported benchmark results, not third-party reproductions; Controversial labels depend on Qwen-family model predictions and may inherit their biases. The report itself notes susceptibility to adversarial prompt bypass, possible mislabeling of specific demographics or languages, higher Stream false positives/negatives on out-of-distribution and low-resource languages, no regional legal or cultural adaptation, PolST being an unreproducible internal dataset, and Safety RL and CARE conclusions resting only on Qwen3-4B and specific setups like WildJailbreak.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen3Guard/main/Qwen3Guard_Technical_Report.pdf)
