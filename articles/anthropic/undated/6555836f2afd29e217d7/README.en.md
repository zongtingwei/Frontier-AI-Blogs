# A Toy Model of Interference Weights

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This preliminary study uses a toy model to explore interference weights arising from superposed weights, showing that even with the correct features found, effective connections between features can contain components that don't improve loss. The authors compare definitions—deviation from ideal relative weights, single-weight ablation loss contribution—and test cheap heuristics like magnitude, attribution, and firing frequency; experiments also show real and interference weights can overlap, so simply deleting small weights is insufficient.

## Practical use

Provides a problem framework for moving from single-sample attribution maps to global circuit analysis, with toy models, ablation definitions, and heuristic filtering methods to inform follow-up research.

## Evidence and limitations

The authors explicitly request low-confidence interpretation: evidence comes mainly from toy models, some not trained to convergence; definitions are not equivalent, exact computation over full models doesn't scale, and whether interference weights are negligible for alignment remains a hypothesis.

[Source](https://transformer-circuits.pub/2025/interference-weights/index.html)
