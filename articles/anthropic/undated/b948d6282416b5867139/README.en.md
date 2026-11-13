# A Mathematical Framework for Transformer Circuits

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Starting from zero- and two-layer attention-only models, the paper rewrites the Transformer as a sum of end-to-end paths propagated along the residual stream, distinguishing QK circuits (which determine attention patterns) from OV circuits (which determine information movement and output influence). It interprets one-layer models as combinations of bigrams and skip-trigrams, and shows how two-layer models compose attention heads into induction heads that predict the next token based on prior occurrences in context. Random repeated-sequence experiments and path ablations support these mechanistic explanations.

## Practical use

Provides concrete methods for mechanistic interpretability research: extracting token relationships from weights, distinguishing Q/K/V compositions, and testing mechanistic hypotheses via freezing attention patterns and path ablation.

## Evidence and limitations

Evidence comes mainly from small models without MLPs, and the math simplifies factors like layer normalization, so it does not fully explain large language models. Positive eigenvalues are only supporting evidence for copying behavior, not sufficient proof.

[Source](https://transformer-circuits.pub/2021/framework/index.html)
