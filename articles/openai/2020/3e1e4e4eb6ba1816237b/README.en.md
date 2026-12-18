# AI and Efficiency: An Analysis of Algorithmic Efficiency Trends

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-05-05

An OpenAI analysis finds that since 2012, the compute needed to reach the same ImageNet classification performance has halved every 16 months; reaching AlexNet-level performance now takes 44x less compute than in 2012, versus only 11x from Moore's law alone. The analysis draws mainly on open-source reproduction implementations, observing a 17-month halving period at the ResNet-50 level, while faster efficiency gains occur on tasks like translation, Go, and Dota 2 over shorter timescales—for example, Transformers used 61x less compute than seq2seq to match WMT'14 English-French translation performance. OpenAI states that algorithmic and hardware efficiency gains multiply, and announces it will begin publicly tracking efficiency SOTA on ImageNet and WMT14.

## Practical use

Provides a quantitative basis for estimating how much of progress in heavily resourced AI tasks comes from algorithms versus hardware, useful for training-cost forecasting, research resource planning, and compute-measurement discussions in AI policy.

## Evidence and limitations

The data points come from only a few tasks, so generalization to other AI tasks is unclear; the analysis covers only final training-run costs of optimized models rather than total development cost, and does not quantify algorithmic breakthroughs needed for first-time capabilities. The authors explicitly decline to speculate on whether the trend can be extrapolated, and the estimates are official analyses rather than experimentally validated results.

[Source](https://openai.com/index/ai-and-efficiency)
