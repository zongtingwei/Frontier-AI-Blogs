# VeOmni Open-Source Framework for Distributed Omni-Modal Model Training

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-14

The blog introduced and open-sourced VeOmni, a PyTorch-native framework whose model-centric design decoupled model code from distributed logic. It composed FSDP, HSDP, sequence parallelism, and expert parallelism and provided unified multimodal APIs, Async-Ulysses, and COMET communication-computation overlap. The team reported over 2,800 tokens/sec/GPU on 128 GPUs and 160K-context support for a 30B omni-modal MoE, and said engineering work that previously took more than a week could be completed in one day, a reduction exceeding 90%.

## Practical use

The paper and code offered implementation references for training text, image, audio, and video models, with parallel strategies configurable for encoders, attention, and MoE layers. The team also reported sequence support of 192K and 96K for 7B and 72B models and stable convergence for three distinct architectures, providing evidence for evaluating long-sequence training designs.

## Evidence and limitations

Throughput, memory results, comparisons favoring VeOmni over TorchTitan, and development-time reductions were self-reported and depended on specific models, clusters of 8 to 128 GPUs, and training configurations. The 500-plus GitHub stars and expansion plans reflected the release period, while stable training convergence did not establish downstream task quality.

[Source](https://seed.bytedance.com/en/blog/bytedance-seed-open-sources-veomni-unlocking-any-modality-model-training)
