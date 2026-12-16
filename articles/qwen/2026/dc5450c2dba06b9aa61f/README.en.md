# Unified Data Selection for LLM Reasoning

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/3d3bea645402c7bfb058f2f9b9f7403604ed197348bc2d6dad8f976dbc5952d1.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-05-21

The report proposes High-Entropy Sum (HES), a training-free data quality metric that sums the entropy of the top 0.5% highest-entropy tokens (or those above an absolute threshold τ=1.6) in each long chain-of-thought sample, capturing cumulative complexity at key branching points. HES is applied to data selection across three training paradigms: in SFT on Qwen3-8B-Base with Mixture-of-Thoughts data, training on the top 20% of samples by HES yields 31.34% average accuracy versus 31.83% for full data, while the lowest 20% subset scores only 11.75%, and dropping the lowest 20% (keeping 80%) reaches 34.61%, exceeding full data; in RFT, HES selection outperforms random selection in both per-query and global pool settings; in RL, an asymmetric sampling strategy (Pos-High, Neg-Rand, keeping only successful trajectories in the top 50% by HES paired with random negatives) achieves 19.26% versus 18.34% for the full batch. The report also finds a 0.6B model can substitute for the 8B model in data filtering (30.20% vs 31.34%), that HES effectiveness is independent of sample length, and that conclusions hold consistently for Qwen3-4B, DeepSeek-R1-Distill-Qwen-7B, Llama-8B and other models and datasets. Self-stated limitations include untested agentic planning tasks, potentially reduced discrimination on open-ended generation with uniformly distributed uncertainty, and HES being a static pre-training-time score.

## Practical use

Useful for filtering long chain-of-thought reasoning training data: in SFT, dropping the lowest 20% by HES beats full-data training, and a 0.6B proxy model can perform filtering, cutting inference cost for large-scale data selection by an order of magnitude; in RFT/RL, HES can be computed during generation with zero extra forward-pass overhead as a training-free trajectory quality signal.

## Evidence and limitations

Results come from self-reported experiments covering math, code, and STEM domains (AIME, HMMT, GPQA-Diamond, LiveCodeBench benchmarks) and Qwen, DeepSeek-R1-distilled, and Llama model families; the report does not explore other reasoning tasks such as agentic planning, discrimination may weaken on tasks with uniformly distributed uncertainty (e.g., open-ended generation), the association between HES and sample quality is an experimental observation rather than causal, and RL experiments use only a 1.5B model due to compute limits.

[Source](https://arxiv.org/pdf/2605.22389)
