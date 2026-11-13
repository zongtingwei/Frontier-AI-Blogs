# Techniques for training large neural networks

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-09

Starting from forward computation, backpropagation, and parameter updates, the post explains how data, pipeline, tensor parallelism, and mixture-of-experts distribute large-model training, and discusses microbatching to reduce pipeline idle time. It then covers sequence parallelism, activation recomputation, mixed precision, data offloading, memory-efficient optimizers, and compression, explaining their trade-offs among memory, communication, and compute overhead.

## Practical use

Works as a conceptual map of distributed training, helping choose techniques for further study based on model size, memory capacity, communication cost, and device utilization.

## Evidence and limitations

It is a technical overview with no optimal configuration applicable to all models and clusters; the benefits of each method depend on model architecture, hardware, and implementation.

[Source](https://openai.com/index/techniques-for-training-large-neural-networks)
