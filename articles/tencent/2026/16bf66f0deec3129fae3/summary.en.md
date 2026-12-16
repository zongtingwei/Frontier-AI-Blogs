---
article_id: 16bf66f0deec3129fae3
source_content_hash: 287534936a834f0d6fd94597f0ae598453d6f108f5df3cc0b42a09a3c7de4804
source_summary_hash: 33f4069e49becb9ae04feef067b688e7f6c326dc276426937bf630d4a1944b08
generated_at: '2026-12-16T04:24:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a larger-batch configuration reduces time-to-target only when its throughput
  gain exceeds its samples-to-target penalty
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:00+00:00'
  input_hash: 98fcf2bad54eefa358675966821d2d94ad63e451cfe05b9ee5a321d0eb7ec85f
---

# Tencent Hunyuan report: When larger batches help scale LLM reinforcement learning

A Tencent Hunyuan report studies whether increasing batch size on fixed hardware can shorten time-to-target in LLM RL, decomposing the problem into algorithm-side (per-sample learning efficiency) and system-side (throughput) layers. The core decision rule is that larger batches reduce time-to-target only when throughput gains exceed the samples-to-target penalty. Algorithm-side experiments used GRPO to train Qwen3-30B-A3B-Instruct-2507 (data from DAPO-MATH-17K, evaluated on AIME 2024/2025 mean@32) and PPO to train an internal Hunyuan 3B active-parameter MoE model. With square-root learning-rate scaling in Adam, GRPO learning curves for P=64–1024 and PPO for B=256–2048 approximately align by cumulative samples (batch-size invariance), with deviations beyond those ranges (e.g., P=2048/4096, B=4096); a fixed-learning-rate control breaks the alignment, with batch doubling increasing samples-to-target by 67%. The system side exploits the asymmetry between generation and training: autoregressive decoding is memory-bandwidth-bound at low concurrency, so larger rollout batches raise PPO generation throughput 2.29x and GRPO 1.36x, while training time grows roughly linearly with batch. Tuned-learning-rate large-batch GRPO configurations cut time-to-target by up to 29% (normalized to 0.71 at P=1024), whereas a fixed-learning-rate P=256 control is 1.42x slower than baseline. The report proposes a two-stage 'align then accelerate' tuning workflow: initialize the learning rate with the square-root rule and estimate the sample penalty, then increase generation concurrency until throughput plateaus, and finally pick the configuration maximizing q/r_N.

## Practical use

Offers engineering teams tuning LLM RL on fixed hardware an actionable batch-selection rule and a two-stage tuning algorithm. It highlights that changing batch size requires retuning the learning rate, and that gradient-norm scaling of -1/2 with batch can serve as a diagnostic for the noise-dominated regime.

## Evidence and limitations

Only the learning rate was retuned, with no exploration of other batch-related hyperparameters; the invariance range is bounded and depends on the specific model, task, reward, and hardware. The report lacks a critical-batch analysis of PPO's critic, GRPO group sizes were only tested at G in {8,16}, system-side throughput numbers are hardware- and deployment-specific, and the appendix Roofline figures are analytical lower bounds rather than end-to-end measurements.

[Source](https://arxiv.org/pdf/2608.29296)
