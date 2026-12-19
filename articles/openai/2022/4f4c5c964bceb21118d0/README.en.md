# Techniques for training large neural networks

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-09

An OpenAI blog post surveys the main methods for parallelizing large-model training across multiple GPUs: data parallelism replicates parameters on multiple GPUs that process different data subsets and average gradients before synchronized updates; pipeline parallelism splits layers across GPUs and uses microbatches to reduce idle bubbles; and tensor parallelism splits matrix multiplications by rows or columns, with examples such as Megatron-LM, PTD-P, and sequence parallelism. It also covers Mixture-of-Experts, where gating activates only part of the weights, and memory-saving strategies including checkpointing, mixed-precision training, offloading (e.g., ZeRO), memory-efficient optimizers (Adafactor), and compression (e.g., Gist).

## Practical use

Helps ML engineers systematically understand the principles, costs, and representative implementations (GPipe, PipeDream, Megatron-LM, GShard, Switch Transformer) of the four parallelism strategies, plus concrete methods for reducing memory usage—useful for designing large-scale distributed training setups or interview preparation.

## Evidence and limitations

The post is conceptual with no performance data or code; it assumes GPU training while noting the ideas apply to other accelerators, and only generally notes that asynchronous synchronization hurts learning efficiency and synchronous methods are used in practice. The post ends with OpenAI recruiting information.

[Source](https://openai.com/index/techniques-for-training-large-neural-networks)
