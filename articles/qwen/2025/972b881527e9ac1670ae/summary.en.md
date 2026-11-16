---
article_id: 972b881527e9ac1670ae
source_content_hash: 6ced40f4b525dbaefcba533f00dbd4a43d9ea5176b482fd4d34c76df19163633
source_summary_hash: 972ad98e3d1c9375434192ea00d70026ef10fce9d054a803e0c84345e9d15e4a
generated_at: '2026-11-16T08:45:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: replaces hard clipping with a smooth, temperature-controlled gating
  function
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:39+00:00'
  input_hash: 3093092e9774892a15efc8192b4a370aa9565f8fd5b71553741a8da37ea1d970
---

# SAPO: A Stable and Performant Reinforcement Learning Method for Training Large Language Models

The Qwen team proposes Soft Adaptive Policy Optimization (SAPO), which replaces the hard clipping in GRPO/GSPO with a smooth, temperature-controlled gating function that continuously down-weights off-policy updates instead of truncating gradients. At the sequence level SAPO approximates GSPO's coherence while only suppressing the few off-policy tokens rather than discarding whole sequences, and it uses a higher temperature for negative advantages (τ_neg > τ_pos) to improve stability for large-vocabulary models. In controlled experiments on Qwen3-30B-A3B math reasoning and large-scale RL training of Qwen3-VL on mixed tasks, the blog reports SAPO outperforms GSPO and GRPO-R2 at equal compute budget on AIME25, HMMT25, BeyondAIME, LiveCodeBench v6, ZebraLogic, and MathVision, without requiring router replay.

## Practical use

Explains the training instability caused by importance-ratio variance in LLM RL and the specific design choices of smooth gating and asymmetric temperatures; useful for teams designing RL objectives or reproducing comparison experiments.

## Evidence and limitations

Results are Qwen's self-reported comparisons on specific models (Qwen3-30B-A3B, Qwen3-VL) and benchmarks, not independently reproduced; the blog gives no concrete numbers and details require the paper (arXiv:2511.20347); applicability to other architectures or tasks is unverified.

[Source](https://qwen.ai/blog?id=sapo)
