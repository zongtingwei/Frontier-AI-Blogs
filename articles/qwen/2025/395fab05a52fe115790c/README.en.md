# Improving MoE Training with Global-Batch Load Balancing

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-01-21

The blog extends MoE load-balancing loss from the micro-batch level to the global-batch level by synchronizing expert-selection frequencies across parallel groups and aggregating losses across micro-batches. Experiments with three model configurations and two data scales report better performance across models, data settings, and tasks, together with clearer domain specialization among experts. Adding a small micro-batch balancing term reduced the update-step time from 1.64 to 1.59 seconds while leaving effectiveness almost unchanged.

## Practical use

This approach can inform MoE training designs that seek better performance and domain-specialized experts while examining the trade-off between global balancing and computational efficiency.

## Evidence and limitations

The reported evidence comes from the language tasks, three MoE configurations, and two data scales described in the blog. Global balancing may reduce micro-batch balance and affect computational efficiency, and its effects in other domains remain a research consideration.

[Source](https://qwenlm.github.io/blog/global-load-balance)
