# When Models Manipulate Manifolds: The Geometry of a Counting Task

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Using Claude 3.5 Haiku's fixed-width text line-breaking as a case study, the authors combine sparse features, attribution graphs, and geometric analysis to trace character counting, line-width estimation, and line-break decisions. Counting is represented by curved manifolds in low-dimensional space, with multiple attention heads cooperatively constructing and transforming these representations before combining with next-word length to decide line breaks. Targeted interventions, ablations, and 'visual illusions' from special characters support the mechanistic account and show how discrete features and continuous geometric descriptions are complementary.

## Practical use

Provides a concrete example for mechanistic interpretability spanning feature discovery, synthetic data analysis, and causal intervention; the geometric lens helps simplify explanations built from many features and interactions.

## Evidence and limitations

Main conclusions come from one model on a specific task; aggregation of line width across lines, multi-token words, and uncertainty handling remain incompletely explained. Biological perception analogies do not imply identical mechanisms, and the geometric analysis is not yet a general automated method.

[Source](https://transformer-circuits.pub/2025/linebreaks/index.html)
