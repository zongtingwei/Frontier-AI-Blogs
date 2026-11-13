# AI and Efficiency

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-05-05

The article measures algorithmic efficiency by the training compute needed to reach a fixed performance level, reporting that since 2012 the compute to reach AlexNet-level performance on ImageNet has halved roughly every 16 months, falling to about 1/44 of the original by the time of analysis. Citing efficiency gains in translation and games, the authors argue algorithmic progress should be evaluated alongside hardware advances, and announce the start of publicly tracking efficiency records for vision and translation.

## Practical use

It provides a fixed-performance basis for comparing the compute cost of models across eras, useful for designing efficiency benchmarks and analyzing research resource allocation.

## Evidence and limitations

The data cover only a few tasks and measurement points, count only the cost of optimized final training runs, and exclude total R&D cost; the authors explicitly do not guarantee the trend generalizes across tasks or continues long term.

[Source](https://openai.com/index/ai-and-efficiency)
