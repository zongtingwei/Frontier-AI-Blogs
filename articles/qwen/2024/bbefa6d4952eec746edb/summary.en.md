---
article_id: bbefa6d4952eec746edb
source_content_hash: 89d6f9cae102073c07022c4816051df8146419605745466bbf368c7180a41973
source_summary_hash: 8a045e45da5345bc23899607cab75d3efbb5f7ecec81a95180cdd9f497917964
generated_at: '2026-11-16T12:47:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the performance improvement compared with 72B comes from increasing
  model size
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:32+00:00'
  input_hash: 2263ff087a94c5cf0b618feda9cd7a3820f777f48b41f890ec4fbed7633298aa
---

# Qwen1.5-110B Release: The First 100B+ Model of the Qwen1.5 Series

The blog introduces Qwen1.5-110B, the first open-source model in the Qwen1.5 series exceeding 100 billion parameters, built with the same Transformer decoder architecture as other series models including GQA, supporting 32K context and multiple languages. Official evaluations show the base model at MMLU 80.4, MATH 49.6, and HumanEval 52.4, comparable to Meta-Llama3-70B; the Chat version scores 8.88 on MT-Bench and 43.90 LC Win Rate on AlpacaEval 2.0, clearly better than Qwen1.5-72B-Chat. The team attributes the improvement over 72B mainly to increased model size, with training recipes largely unchanged.

## Practical use

Provides comparison data between the 110B model and Llama-3-70B and Mixtral-8x22B on the same benchmarks, plus specific evidence on how scale affects chat model quality, useful as reference for studying the relationship between model size and performance.

## Evidence and limitations

Scores are officially self-reported; the attribution of performance differences to model size is the team's judgment; the 32K context and multilingual claims lack detailed evaluation tables; framework support information is subject to the Qwen1.5 blog at the time.

[Source](https://qwenlm.github.io/blog/qwen1.5-110b)
