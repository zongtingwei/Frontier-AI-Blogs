# How Claude is uplifting biomolecular modeling

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-17

The article reports that an internal general research model, under human supervision, optimized more than 30 biomolecular models, achieving roughly a 4x average speedup with slight precision loss through FlashPairformer kernels and model-specific changes, and close to 2x when outputs were identical. A low-memory mode supported accurate modeling of some complexes over 10,000 tokens and inference on systems over 70,000 tokens on a single node. In binder protein design across 16 targets, a simplified workflow reached ipSAE computational scores similar to prior approaches using about 1% of the GPU hours.

## Practical use

Provides open-source references for optimizing inference in structure prediction, protein design, and genome models, and shows how combining kernel optimization, caching, and memory management can lower research compute costs.

## Evidence and limitations

Very large systems of over 30,000 to 70,000 tokens completed inference but their structure predictions were incorrect, and the binder protein results are computational scores that cannot be equated with wet-lab binding or clinical efficacy. Validation of the more than 5,000 designs in the competition remains a follow-up plan.

[Source](https://www.anthropic.com/research/claude-uplifts-biomolecular-modeling)
