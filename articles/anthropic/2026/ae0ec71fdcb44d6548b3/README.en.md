# An off switch for dual-use knowledge in AI models

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-08

The article introduces GRAM, a preliminary research method that adds auxiliary modules organized by knowledge category to each Transformer layer. When dual-use data is encountered, the general-purpose weights are temporarily frozen and only the corresponding module is updated, allowing relevant capabilities to be removed or retained after training. Tests on synthetic stories, mixed real text, and models from 50 million to 5 billion parameters reportedly show that removing modules performs close to pretraining data filtering without degrading general performance; the four module types yield 16 configurations, and resistance to small malicious fine-tuning recovery attempts is also close to the filtering baseline.

## Practical use

Provides a method reference for research on configurable knowledge access control, pretraining gradient routing, and comparisons with data filtering and post-training unlearning.

## Evidence and limitations

It has not been applied to Claude production models or validated at frontier scale or in production training pipelines. Evaluation mainly measures next-token prediction rather than real downstream tasks, and whether knowledge and general capabilities can be fully separated remains an open question.

[Source](https://www.anthropic.com/research/off-switch-dual-use)
