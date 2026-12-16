# Tencent Hunyuan report: When larger batches help scale LLM reinforcement learning

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/4b9e1bce794a3f883c9e21115d002e557c4a0b4555fbca1fe914ec16c3f425be.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-09-01

A Tencent Hunyuan report studies whether increasing batch size on fixed hardware can shorten time-to-target in LLM RL, decomposing the problem into algorithm-side (per-sample learning efficiency) and system-side (throughput) layers. The core decision rule is that larger batches reduce time-to-target only when throughput gains exceed the samples-to-target penalty. Algorithm-side experiments used GRPO to train Qwen3-30B-A3B-Instruct-2507 (data from DAPO-MATH-17K, evaluated on AIME 2024/2025 mean@32) and PPO to train an internal Hunyuan 3B active-parameter MoE model. With square-root learning-rate scaling in Adam, GRPO learning curves for P=64–1024 and PPO for B=256–2048 approximately align by cumulative samples (batch-size invariance), with deviations beyond those ranges (e.g., P=2048/4096, B=4096); a fixed-learning-rate control breaks the alignment, with batch doubling increasing samples-to-target by 67%. The system side exploits the asymmetry between generation and training: autoregressive decoding is memory-bandwidth-bound at low concurrency, so larger rollout batches raise PPO generation throughput 2.29x and GRPO 1.36x, while training time grows roughly linearly with batch. Tuned-learning-rate large-batch GRPO configurations cut time-to-target by up to 29% (normalized to 0.71 at P=1024), whereas a fixed-learning-rate P=256 control is 1.42x slower than baseline. The report proposes a two-stage 'align then accelerate' tuning workflow: initialize the learning rate with the square-root rule and estimate the sample penalty, then increase generation concurrency until throughput plateaus, and finally pick the configuration maximizing q/r_N.

## Practical use

Offers engineering teams tuning LLM RL on fixed hardware an actionable batch-selection rule and a two-stage tuning algorithm. It highlights that changing batch size requires retuning the learning rate, and that gradient-norm scaling of -1/2 with batch can serve as a diagnostic for the noise-dominated regime.

## Evidence and limitations

Only the learning rate was retuned, with no exploration of other batch-related hyperparameters; the invariance range is bounded and depends on the specific model, task, reward, and hardware. The report lacks a critical-batch analysis of PPO's critic, GRPO group sizes were only tested at G in {8,16}, system-side throughput numbers are hardware- and deployment-specific, and the appendix Roofline figures are analytical lower bounds rather than end-to-end measurements.

[Source](https://arxiv.org/pdf/2608.29296)
