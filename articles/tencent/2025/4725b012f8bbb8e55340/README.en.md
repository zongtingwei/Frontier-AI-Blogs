# Hunyuan-TurboS: Advancing Large Language Models through Mamba-Transformer Synergy and Adaptive Chain-of-Thought

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/2193a6b9c8386018468bb3dde9e4ec05b6801f6eec8854520de71363651fbde3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-05-22

Tencent's technical report describes Hunyuan-TurboS, a hybrid Transformer-Mamba2 MoE model with 560B total and 56B activated parameters across 128 layers (64 FFN, 57 Mamba2, 7 Attention) in interleaved AMF/MF blocks, where Mamba2 layers give linear complexity and GQA reduces KV cache; each FFN has 1 shared plus 32 routed experts with 1 shared + 2 activated per token. The model was pretrained on 16T tokens with context extended from 4K to 32K then 256K via NTK-aware positional encoding, and the report claims it is the first industrially deployed large-scale Mamba-architecture model. Post-training included SFT on 3M instructions, adaptive short/long CoT fusion (teacher-model SFT plus RL with difficulty-adaptive reward and CoT compression reward), multi-round Deliberation Learning using multiple LLM reviewers with human expert oversight, and two-stage GRPO RL (300K STEM reasoning samples, then 160K general instructions); Hunyuan-TurboS-20250416 scored 1356 on LMSYS Chatbot Arena (top 7 of 239 models, first in Chinese/French/Spanish), averaged 77.9% across 23 benchmarks, scored 90.0 on MATH and 56.7 on AIME2024, approached DeepSeek-R1's Arena performance using ~52.8% of its generated tokens, and the AngelHCF inference framework delivered ~1.8x speedup over the pure-Transformer Hunyuan-Turbo.

## Practical use

Useful for concrete details of large-scale hybrid Mamba-Transformer layer ratios (5.5% Attention, 44.5% Mamba2, 50% FFN), the adaptive short/long CoT training pipeline and reward design, GRPO implementation details (token-level KL, dynamic sampling, in-group reward adjustment), and inference engineering for hybrid architectures (Mamba kernels, fp32 state precision), informing efficient long-context model design.

## Evidence and limitations

All data and evaluations are Tencent self-reported; some comparisons rely on closed-source API-based models, and benchmark and Arena scores change over time. The token-efficiency comparison used a self-built test set of ~6K samples (30% STEM, 70% general), and benchmark scores reflect specific evaluation settings, not comprehensive conclusions about real-world performance or safety.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan-TurboS/main/Hunyuan-Turbos_Report.pdf)
