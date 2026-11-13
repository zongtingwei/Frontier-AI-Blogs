# Improved techniques for training consistency models

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-06-20

The article studies consistency training that learns directly from data without distillation, improving quality by removing the exponential moving average from the teacher consistency model, adopting the Pseudo-Huber loss, a log-normal noise schedule, and progressively doubling the number of discrete steps. The authors report one-step sampling FID of 2.51 on CIFAR-10 and 3.25 on ImageNet 64x64, and two-step FID of 2.24 and 2.77, surpassing distillation methods in the stated comparisons.

## Practical use

Offers concrete technical leads for reproducing and improving consistency training, especially for studying how teacher updates, loss functions, and noise schedules affect few-step generation quality.

## Evidence and limitations

Results come from author-reported experiments on image benchmarks; the overview does not provide the independent contribution of each change, full hyperparameters, or compute costs, so general superiority cannot be concluded.

[Source](https://openai.com/index/improved-techniques-for-training-consistency-models)
