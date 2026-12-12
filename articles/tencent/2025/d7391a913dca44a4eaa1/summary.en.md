---
article_id: d7391a913dca44a4eaa1
source_content_hash: 80bd74c165b77b20d49ee0b8c1055d85959de08064cf6827af5bd97a36f71e81
source_summary_hash: 0e614d0f6b73f9740b46d1945263d46b047f8c14c43ee75a5a01fda576a226ce
generated_at: '2026-12-11T03:20:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: comprising 80 billion total parameters, yet activating only 13 billion
  parameters per input
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:19+00:00'
  input_hash: e992fb472fb6ab728427cf9f7ce3c343b8344086fd907a5d026218900dc54f0a
---

# Hunyuan-A13B Technical Report

Tencent Hunyuan's technical report introduces Hunyuan-A13B, an open-source fine-grained MoE LLM with 80B total parameters and only 13B activated per token, using 1 shared expert plus 64 non-shared experts with 8 activated, combined with GQA and SwiGLU. Pretraining used about 20T tokens (including 250B high-quality STEM tokens), with annealing and long-context stages extending the window to 256K; post-training followed a four-stage pipeline (reasoning SFT → reasoning RL → general SFT → general RL) using GRPO, a result reward model, and sandbox feedback for 36 programming languages, plus dual-mode chain-of-thought (fast/slow thinking switched via /think and /no think tags). Reported evaluations: the base model beats Hunyuan-Large (which activates ~4x more parameters) on 12 of 14 benchmarks; the post-trained model scores 87.3 on AIME2024, 89.1 on BBH, 84.7 on ZebraLogic, and leads on agent benchmarks including BFCL v3 (78.3), τ-Bench (54.7), ComplexFuncBench (61.2), and C3-Bench (63.5); RULER QA subtasks average 76.7, holding 73.9 in the 64K–128K range. The report also cites throughput of about 1982 tokens/s at batch 32, 2048 input tokens, and 14336 output tokens.

## Practical use

Provides concrete details on MoE architecture choices (shared-expert experiments), the four-stage post-training pipeline and dual-mode CoT, plus benchmarks comparing a 13B-activated model against larger models—useful for selecting models for low-resource deployment and agent scenarios.

## Evidence and limitations

All results are self-reported benchmarks, and comparison targets and internal benchmarks (e.g., ArtifactsBench, LengthCtrl, ComplexNLU) were designed by the vendor, with possible data contamination and selection bias; throughput was measured under specific batch and length settings and will vary by framework and hardware. No independent third-party reproduction is provided.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan-A13B/main/report/Hunyuan_A13B_Technical_Report.pdf)
