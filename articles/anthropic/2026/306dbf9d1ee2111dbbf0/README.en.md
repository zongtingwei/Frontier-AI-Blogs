# Modular Pretraining Enables Access Control

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-08

The article proposes Gradient-Routing Assisted Modules (GRAM), which selectively update general weights and domain modules during pretraining to isolate sensitive knowledge, allowing a single training run to produce a model switchable across multiple capability configurations. Experiments covered synthetic stories plus dual-use data in virology and cybersecurity at 50 million to 5 billion parameter scales, with performance approaching models trained on separately filtered data. Experiments on composing capabilities and incomplete labeling also suggested potential advantages over LoRA.

## Practical use

Provides a research reference for implementing per-domain model capability access control, with experimental comparisons to data filtering, LoRA, and post-hoc unlearning approaches.

## Evidence and limitations

The method has not been used in production models and evaluation relies mainly on loss metrics, with no validation at frontier scale or on downstream dangerous tasks. Scale advantages are relative to baselines, larger models may still have higher absolute capability after removal, and capability entanglement remains unsolved.

[Source](https://alignment.anthropic.com/2026/modular-pretraining)
