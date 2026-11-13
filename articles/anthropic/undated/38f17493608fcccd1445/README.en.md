# Cost-Effective Constitutional Classifiers via Representation Re-use

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

The research reuses the main model's internal representations, using linear probes or retraining only the final layer to identify prompts seeking bioweapons information. On a fixed test set, the final-layer classifier performed close to an independent classifier with roughly a quarter of the main model's parameters, and EMA probes achieved competitive detection with very low added compute; used as the first-stage screen in a two-stage system, the approach could cut costs by more than tenfold under the paper's cost assumptions, with no clear performance loss.

## Practical use

Provides a low-cost architecture reference for safety monitoring, covering per-token EMA scoring, shared-backbone final-layer classifiers, and cascaded screening, and explains how to focus on detection in low-false-positive regimes.

## Evidence and limitations

The detectors were not tested against adaptive adversarial attacks, and results are mainly limited to bioweapon-related input classification. Costs are illustrative estimates based on architecture and input length assumptions; first-stage misses could bypass the stronger downstream classifier.

[Source](https://alignment.anthropic.com/2025/cheap-monitors)
