# Qwen3 Technical Report

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/84a5e2b1fa04bb774bf12ae606d1e6d9dd2147ed2ebe78a4cfeb91ba380ffdd5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-05-15

The report introduces the Qwen3 open-source model family: 6 dense models (0.6B to 32B) and 2 MoE models, including Qwen3-30B-A3B and flagship Qwen3-235B-A22B (235B total, 22B active per token), using GQA, QK-Norm, a 128-expert MoE without shared experts, and global-batch load-balancing loss. Pretraining used about 36 trillion tokens across 119 languages and dialects in three stages (general knowledge, reasoning enhancement, long context, extending sequence length from 4,096 to 32,768). Post-training uses four stages (long CoT cold start, reasoning RL, thinking mode fusion, general RL); lightweight models were trained via strong-to-weak distillation using about 1/10 of the GPU hours, and the /think and /no_think flags let one model switch between thinking and non-thinking modes with thinking budget control. Qwen3-235B-A22B in thinking mode scores 85.7 on AIME'24, 81.5 on AIME'25, 70.7 on LiveCodeBench v5, and 70.8 on BFCL v3, beating open-source baselines like DeepSeek-R1 and Qwen2.5 and narrowing the gap to closed models. The report notes reasoning scores on AIME'24 and LiveCodeBench dropped after Thinking Mode Fusion and General RL—an accepted generality trade-off—and thinking mode slightly lowers RULER long-context results. All models are released under Apache 2.0.

## Practical use

Useful for understanding the architecture parameters of each Qwen3 scale, the three-stage pretraining and four-stage post-training details, how thinking budget control is implemented, and benchmark comparisons between open and closed models at similar scale, informing model selection and training pipeline design.

## Evidence and limitations

Scores are officially self-reported; AIME results are multi-sample averages, some baseline scores come from third-party leaderboards, and evaluation setups vary across benchmarks. The report acknowledges reasoning-task score drops late in post-training and negative effects of thinking mode on long-context retrieval; results reflect the report's publication time.

[Source](https://arxiv.org/pdf/2505.09388)
