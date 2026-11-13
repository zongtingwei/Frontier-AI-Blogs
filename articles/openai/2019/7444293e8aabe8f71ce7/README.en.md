# Transfer of Adversarial Robustness Between Perturbation Types

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-05-03

The study examines whether deep networks' robustness to one perturbation type transfers to others, applying 32 attacks across 5 types to adversarially trained models on a 100-class ImageNet subset. Results show that assessing transfer requires covering different perturbation magnitudes, and defense against one perturbation does not necessarily improve robustness to other types and sometimes degrades it, leading the authors to recommend multi-type, multi-magnitude defensive evaluation.

## Practical use

It directly informs the design of adversarial defense testing matrices, reminding evaluators not to use a single attack type as a proxy for overall robustness.

## Evidence and limitations

These are empirical results on a specific data subset, set of trained models, and attack collection; the summary omits the concrete attack list, effect numbers, and any guarantees for arbitrary perturbations.

[Source](https://openai.com/index/transfer-of-adversarial-robustness-between-perturbation-types)
