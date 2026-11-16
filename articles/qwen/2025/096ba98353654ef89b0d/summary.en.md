---
article_id: 096ba98353654ef89b0d
source_content_hash: a6ecd12b92be158bbdfa9f474b422b1124967eaf9c0d13b9f21389cc96c88321
source_summary_hash: 72b19c2b81df37538d33e77063b7dffdad95edc084627058f212a3c58f079030
generated_at: '2026-11-16T12:47:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: process 1M-token inputs **3x to 7x** faster
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:12+00:00'
  input_hash: b400fb31f09b7116abd32e0789e4e2ade41384f1a841ddf4762878b85a58df6d
---

# Qwen2.5-1M: Open-Source Models with 1M-Token Context

The blog introduces the open-source Qwen2.5-7B-Instruct-1M and 14B-Instruct-1M, the first open-source Qwen models extended to 1M-token context, along with an open-sourced vLLM-based inference framework. Training used progressive extension (4K to 256K pretraining, two-stage SFT, short-text RL), combined with Dual Chunk Attention length extrapolation and MInference-based sparse attention improvements, achieving 3.2x to 6.7x prefill speedup on 1M-token inputs. Official evaluations report the 14B model surpassing Qwen2.5-Turbo and GPT-4o-mini on most long-context tasks.

## Practical use

Useful for learning the specific techniques of long-context training, length extrapolation, and sparse-attention inference; provides step-by-step local deployment guidance including VRAM requirements (at least 120GB for 7B, 320GB for 14B) and vLLM launch parameter examples.

## Evidence and limitations

Long-context evaluations are self-reported; the instruct models were trained on 256K context with 1M relying on extrapolation; VRAM and speedup figures are official test results under specific GPU configurations.

[Source](https://qwenlm.github.io/blog/qwen2.5-1m)
