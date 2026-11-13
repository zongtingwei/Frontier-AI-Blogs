# CLIP: Connecting text and images

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-01-05

The article introduces CLIP, which uses contrastive learning on internet image-text pairs to build zero-shot image classifiers from natural-language class descriptions without task-specific retraining. The team evaluated transfer across 30+ datasets, reporting zero-shot ImageNet performance comparable to the original ResNet-50 and robustness gaps reduced by up to 75% on the datasets tested. It also notes that class wording and label sets affect both accuracy and bias.

## Practical use

Serves as a methodological reference for open-category image classification and cross-dataset evaluation, showing that zero-shot transfer, prompt design, and label-introduced bias should be examined together.

## Evidence and limitations

Counting, distance judgment, fine-grained classification, and out-of-distribution images remain weaknesses; benchmark results do not guarantee real-world deployment performance and do not eliminate privacy or surveillance risks.

[Source](https://openai.com/index/clip)
