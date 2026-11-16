# SAPO: A Stable and Performant Reinforcement Learning Method for Training Large Language Models

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-05

The Qwen team proposes Soft Adaptive Policy Optimization (SAPO), which replaces the hard clipping in GRPO/GSPO with a smooth, temperature-controlled gating function that continuously down-weights off-policy updates instead of truncating gradients. At the sequence level SAPO approximates GSPO's coherence while only suppressing the few off-policy tokens rather than discarding whole sequences, and it uses a higher temperature for negative advantages (τ_neg > τ_pos) to improve stability for large-vocabulary models. In controlled experiments on Qwen3-30B-A3B math reasoning and large-scale RL training of Qwen3-VL on mixed tasks, the blog reports SAPO outperforms GSPO and GRPO-R2 at equal compute budget on AIME25, HMMT25, BeyondAIME, LiveCodeBench v6, ZebraLogic, and MathVision, without requiring router replay.

## Practical use

Explains the training instability caused by importance-ratio variance in LLM RL and the specific design choices of smooth gating and asymmetric temperatures; useful for teams designing RL objectives or reproducing comparison experiments.

## Evidence and limitations

Results are Qwen's self-reported comparisons on specific models (Qwen3-30B-A3B, Qwen3-VL) and benchmarks, not independently reproduced; the blog gives no concrete numbers and details require the paper (arXiv:2511.20347); applicability to other architectures or tasks is unverified.

[Source](https://qwen.ai/blog?id=sapo)
