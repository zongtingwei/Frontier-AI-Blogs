---
article_id: b44c829b27028fd75a53
source_content_hash: 0c059122583f1c73bd0fef464c1f23496dd4ba3de104a2245ce61ab7dab55615
source_summary_hash: 96518e9472dc203560a3b404b9c46961759657e7bf3f0581cb4036767a8aac79
generated_at: '2026-11-16T06:35:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: optimize more than 30 deep learning models trained for a variety of
  biological tasks
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:38:05+00:00'
  input_hash: 003337b95859f2534de744d8aad84fb2c557f0dc0a33267d98eb4ac1d1017165
---

# How Claude is uplifting biomolecular modeling

Anthropic reports that Claude optimized over 30 open-source deep learning models for structure prediction, protein design, protein language models, and genomics, achieving roughly 4x average speedups (nearly 2x with consistent outputs). It also developed a FlashPairformer kernel, 2.7-2.9x faster than the existing standard on triangle attention and 1.7-3.2x faster on multiplication, and a low-memory Big mode enabling modeling of systems over 10,000 tokens on a single NVIDIA GPU node. Combining these optimizations, a single Claude model matched prior de novo protein binder designs' in silico ipSAE scores on 16 targets using about 1/100 of the GPU hours (about $150 in GPU and token costs), with the optimized code open-sourced.

## Practical use

Researchers can directly use the open-source optimized code to speed up inference for models like AlphaFold3, OpenFold3, and Boltz-2; the Big mode enables structure prediction of large molecular machines on a single node; protein design competition and application entry information is provided for participants.

## Evidence and limitations

The speedups and design results are Anthropic self-reported in silico metrics (e.g., ipSAE), and their predictive value for wet-lab binding is a third-party literature conclusion; this post contains no new wet-lab validation. Predictions for very large systems (31,000-70,000 tokens) were incorrect, and prior usage of up to $10,000 and ~2,500 H100 GPU hours per target shows the results depend on substantial compute.

[Source](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)
