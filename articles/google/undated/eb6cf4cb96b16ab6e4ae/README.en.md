# Hierarchical Representations for Efficient Architecture Search (ICLR 2018 report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d8216e53185b6cb58ce833890fa4b52e4d4a10eadf6d5ffc1c8b1db9cf7cf5d8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The paper proposes hierarchical genetic representations for neural architectures: six primitive operations (1x1 convolution, 3x3 depthwise/separable convolution, max/average pooling, identity) form low-level motifs that are recursively composed into higher-level motifs, with the top-level motif stacked into a full network. Search on CIFAR-10 (40K train/10K validation split) used asynchronous evolutionary search with tournament selection (5% of population), 200 GPU workers, and fitness averaged over 4 training runs of small models (c0=16, N=1) for 5000 steps (~1 hour per architecture on a P100). After 7000 evolution steps, the best architecture achieved 3.75%±0.12% CIFAR-10 test error at c0=64 (3.63%±0.10% at c0=128) and 20.3% top-1 / 5.2% top-5 error on ImageNet with 64M parameters; random search with 200 samples reached 4.04% in about an hour, showing the search space design contributes as much as the search algorithm.

## Practical use

Useful for concrete implementation details of hierarchical search spaces and asynchronous evolutionary search (mutation, diverse initialization, tournament selection, fitness variance handling), and as empirical evidence that search space design matters as much as the search algorithm.

## Evidence and limitations

Results are limited to image classification with the report's hardware setup (200 GPUs, 1.5 days of evolution); fitness estimation is sensitive to optimization variance and requires averaging 4 training runs. The 'best' claim is relative to evolutionary methods published at submission time, the report notes later work (Real et al., 2018) updated progress, and no weight inheritance was used.

[Source](https://arxiv.org/pdf/1711.00436)
