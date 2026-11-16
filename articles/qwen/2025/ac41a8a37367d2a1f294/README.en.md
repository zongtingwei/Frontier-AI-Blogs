# SAPO: Soft Adaptive Policy Optimization — replacing hard clipping with temperature-controlled soft gating

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/a413610718e93f3519de9ce3cf31511ec07a283784d8fb68b3d61b9891efdd0f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-12-02

The Qwen team proposes Soft Adaptive Policy Optimization (SAPO), a policy-gradient method for LLM RL training that replaces the hard clipping in GRPO/GSPO with a temperature-controlled sigmoid soft gate, forming a continuous trust region: gradients are preserved when token importance ratios are near 1 and smoothly decayed rather than truncated when they deviate. Asymmetric temperatures (τneg > τpos) make negative-token gradients decay faster, suppressing instability from negative-gradient diffusion over large vocabularies. Theoretically, under small step sizes and low within-sequence log-ratio dispersion, token-level gating converges to GSPO-style sequence-level soft gating with an error bound of τ²/4·Var; empirical statistics from Qwen3-30B-A3B and Qwen3-4B cold-start checkpoints (over 10⁵ sequences, 10⁹ tokens) show these assumptions mostly hold, with sequence log-ratio variance typically below 0.02. In controlled experiments on a cold-start model fine-tuned from Qwen3-30B-A3B-Base, SAPO (τpos=1.0, τneg=1.05) trained more stably with higher Pass@1 than GSPO and GRPO-R2 on AIME25, HMMT25, and BeyondAIME, while the baselines collapsed early without SAPO needing routing replay; temperature ablations showed τneg=1.05 most stable and τneg=0.95 least stable. In large-scale Qwen3-VL-30B-A3B training, SAPO beat both baselines on aggregate validation scores at equal compute across AIME25, LiveCodeBench v6, ZebraLogic, MathVision, with consistent gains across MoE and dense architectures and model sizes.

## Practical use

Offers an alternative algorithm design between token-level (GRPO) and sequence-level (GSPO) RL training for LLMs, with complete objective, gradient forms, and reproducible hyperparameters (τpos=1.0, τneg=1.05); its ablations of soft gating and asymmetric temperatures serve as a reference for handling off-policy tokens and negative-gradient instability when designing RL optimizers.

## Evidence and limitations

Results come from cold-start RL training on Qwen-family models (Qwen3-30B-A3B, Qwen3-4B, Qwen3-VL-30B-A3B), with evaluation focused on math reasoning (AIME25, HMMT25, BeyondAIME) and four Qwen3-VL benchmarks; comparisons were only made at equal training budgets, and sequence-level convergence relies on two empirical assumptions (small step size, low dispersion), with wider variance distributions in MoE models. The report gives no per-benchmark final score details for the three algorithms and evaluates no other model families or task domains, so conclusions should be extrapolated cautiously.

[Source](https://arxiv.org/pdf/2511.20347)
