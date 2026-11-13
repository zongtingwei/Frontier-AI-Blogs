# Image GPT

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-06-17

The article applies the GPT-2 architecture directly to pixel sequence prediction, showing that generative training without image labels can learn visual features useful for classification. Findings include a link between generative performance and feature quality, with intermediate-layer features often better for classification than the final layer; OpenAI reported leading results on some small datasets and up to 72% ImageNet linear-probe accuracy. The work mainly demonstrated that a general sequence model can learn across domains.

## Practical use

Provides an experimental reference for studying generative pre-training, feature-layer selection, and trade-offs between domain-structural priors and compute scale.

## Evidence and limitations

Training used only low-resolution images and was computationally expensive—iGPT-L required roughly 2,500 V100 GPU-days versus about 70 for MoCo—and ImageNet results still trailed SimCLR, so no practical advantage should be claimed on this basis.

[Source](https://openai.com/index/image-gpt)
