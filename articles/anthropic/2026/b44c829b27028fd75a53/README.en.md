# How Claude is uplifting biomolecular modeling

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-17

Anthropic reports that Claude optimized over 30 open-source deep learning models for structure prediction, protein design, protein language models, and genomics, achieving roughly 4x average speedups (nearly 2x with consistent outputs). It also developed a FlashPairformer kernel, 2.7-2.9x faster than the existing standard on triangle attention and 1.7-3.2x faster on multiplication, and a low-memory Big mode enabling modeling of systems over 10,000 tokens on a single NVIDIA GPU node. Combining these optimizations, a single Claude model matched prior de novo protein binder designs' in silico ipSAE scores on 16 targets using about 1/100 of the GPU hours (about $150 in GPU and token costs), with the optimized code open-sourced.

## Practical use

Researchers can directly use the open-source optimized code to speed up inference for models like AlphaFold3, OpenFold3, and Boltz-2; the Big mode enables structure prediction of large molecular machines on a single node; protein design competition and application entry information is provided for participants.

## Evidence and limitations

The speedups and design results are Anthropic self-reported in silico metrics (e.g., ipSAE), and their predictive value for wet-lab binding is a third-party literature conclusion; this post contains no new wet-lab validation. Predictions for very large systems (31,000-70,000 tokens) were incorrect, and prior usage of up to $10,000 and ~2,500 H100 GPU hours per target shows the results depend on substantial compute.

[Source](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)
