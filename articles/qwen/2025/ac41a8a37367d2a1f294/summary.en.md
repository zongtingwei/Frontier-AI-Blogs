---
article_id: ac41a8a37367d2a1f294
source_content_hash: 5a5600e470bcefe6b44a635c5898e336d7a5d9a77d3ee5679fcfd677297d1073
source_summary_hash: 46d613a9358e1146fb80a48e91985739dd72f877b7381c37183b8f9022879b99
generated_at: '2026-11-16T15:49:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: replaces hard clipping with a smooth, temperature-controlled gate that
  adaptively atten-
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 5405e3d0b7b6778a0ce33e9a53b4ff1b99c7ea613ac68b82228c5c088cc082e3
---

# SAPO: Soft Adaptive Policy Optimization — replacing hard clipping with temperature-controlled soft gating

The Qwen team proposes Soft Adaptive Policy Optimization (SAPO), a policy-gradient method for LLM RL training that replaces the hard clipping in GRPO/GSPO with a temperature-controlled sigmoid soft gate, forming a continuous trust region: gradients are preserved when token importance ratios are near 1 and smoothly decayed rather than truncated when they deviate. Asymmetric temperatures (τneg > τpos) make negative-token gradients decay faster, suppressing instability from negative-gradient diffusion over large vocabularies. Theoretically, under small step sizes and low within-sequence log-ratio dispersion, token-level gating converges to GSPO-style sequence-level soft gating with an error bound of τ²/4·Var; empirical statistics from Qwen3-30B-A3B and Qwen3-4B cold-start checkpoints (over 10⁵ sequences, 10⁹ tokens) show these assumptions mostly hold, with sequence log-ratio variance typically below 0.02. In controlled experiments on a cold-start model fine-tuned from Qwen3-30B-A3B-Base, SAPO (τpos=1.0, τneg=1.05) trained more stably with higher Pass@1 than GSPO and GRPO-R2 on AIME25, HMMT25, and BeyondAIME, while the baselines collapsed early without SAPO needing routing replay; temperature ablations showed τneg=1.05 most stable and τneg=0.95 least stable. In large-scale Qwen3-VL-30B-A3B training, SAPO beat both baselines on aggregate validation scores at equal compute across AIME25, LiveCodeBench v6, ZebraLogic, MathVision, with consistent gains across MoE and dense architectures and model sizes.

## Practical use

Offers an alternative algorithm design between token-level (GRPO) and sequence-level (GSPO) RL training for LLMs, with complete objective, gradient forms, and reproducible hyperparameters (τpos=1.0, τneg=1.05); its ablations of soft gating and asymmetric temperatures serve as a reference for handling off-policy tokens and negative-gradient instability when designing RL optimizers.

## Evidence and limitations

Results come from cold-start RL training on Qwen-family models (Qwen3-30B-A3B, Qwen3-4B, Qwen3-VL-30B-A3B), with evaluation focused on math reasoning (AIME25, HMMT25, BeyondAIME) and four Qwen3-VL benchmarks; comparisons were only made at equal training budgets, and sequence-level convergence relies on two empirical assumptions (small step size, low dispersion), with wider variance distributions in MoE models. The report gives no per-benchmark final score details for the three algorithms and evaluates no other model families or task domains, so conclusions should be extrapolated cautiously.

[Source](https://arxiv.org/pdf/2511.20347)
