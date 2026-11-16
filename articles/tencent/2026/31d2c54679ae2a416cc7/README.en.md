# When Larger Batches Speed Up LLM Reinforcement Learning: Tencent Hunyuan's Analysis of Sample and System Efficiency

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-22

The blog expresses RL training efficiency as the product of sample efficiency and system efficiency: larger batches reduce time to the same validation target only when throughput gains exceed the additional sample cost. Experiments with GRPO on Qwen3-30B-A3B and PPO on an internal 3B model, using square-root learning-rate rescaling, maintained approximately constant per-sample learning effectiveness over a limited batch-size range. In GRPO, increasing P from 128 to 1024 reduced training time to 0.71 times the baseline without adding GPUs, but P=2048/4096 increased sample requirements by 60% and made training slower.

## Practical use

The blog offers a practical two-stage process for choosing RL batch sizes: first retune the learning rate and compare learning curves at equal cumulative response counts to estimate the sample-cost ratio r_N, then measure end-to-end throughput q and choose the feasible configuration that maximizes q/r_N. This can help avoid slowdowns from indiscriminately increasing batch size.

## Evidence and limitations

The findings come from experiments with specific models, GRPO/PPO, and in-house infrastructure; the batch-size range over which per-sample learning remains stable and the throughput gains depend on the model, task, and hardware. Learning-curve alignment is approximate, actor and critic gradient norms scale differently, and transfer across architectures and models remains to be studied.

[Source](https://hunyuan.tencent.com/blog/100116)
