# Hunyuan-A13B Technical Report

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/fb65faa6ead1de01ee59c9cdc1545dc04c3057f0ffcb32fdc10844b0fc02fac0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-26

Tencent Hunyuan's technical report introduces Hunyuan-A13B, an open-source fine-grained MoE LLM with 80B total parameters and only 13B activated per token, using 1 shared expert plus 64 non-shared experts with 8 activated, combined with GQA and SwiGLU. Pretraining used about 20T tokens (including 250B high-quality STEM tokens), with annealing and long-context stages extending the window to 256K; post-training followed a four-stage pipeline (reasoning SFT → reasoning RL → general SFT → general RL) using GRPO, a result reward model, and sandbox feedback for 36 programming languages, plus dual-mode chain-of-thought (fast/slow thinking switched via /think and /no think tags). Reported evaluations: the base model beats Hunyuan-Large (which activates ~4x more parameters) on 12 of 14 benchmarks; the post-trained model scores 87.3 on AIME2024, 89.1 on BBH, 84.7 on ZebraLogic, and leads on agent benchmarks including BFCL v3 (78.3), τ-Bench (54.7), ComplexFuncBench (61.2), and C3-Bench (63.5); RULER QA subtasks average 76.7, holding 73.9 in the 64K–128K range. The report also cites throughput of about 1982 tokens/s at batch 32, 2048 input tokens, and 14336 output tokens.

## Practical use

Provides concrete details on MoE architecture choices (shared-expert experiments), the four-stage post-training pipeline and dual-mode CoT, plus benchmarks comparing a 13B-activated model against larger models—useful for selecting models for low-resource deployment and agent scenarios.

## Evidence and limitations

All results are self-reported benchmarks, and comparison targets and internal benchmarks (e.g., ArtifactsBench, LengthCtrl, ComplexNLU) were designed by the vendor, with possible data contamination and selection bias; throughput was measured under specific batch and length settings and will vary by framework and hardware. No independent third-party reproduction is provided.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan-A13B/main/report/Hunyuan_A13B_Technical_Report.pdf)
