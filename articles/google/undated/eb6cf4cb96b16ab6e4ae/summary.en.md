---
article_id: eb6cf4cb96b16ab6e4ae
source_content_hash: 98bef777a230b383c638193c65e05d186b624d3ee9f0ccf06cd353c3ef38263d
source_summary_hash: 690717fc2c4b681949db3846b2d54c08c47b71123f01bd17e985c0c6fa9dfd65
generated_at: '2026-11-16T15:51:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: obtaining top-1 error of 3.6% on CIFAR-10 and 20.3% when transferred
  to ImageNet
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 07281f605da919f7eca026d3615b9208a8b9cb66a9c06627cfbed22509551193
---

# Hierarchical Representations for Efficient Architecture Search (ICLR 2018 report)

The paper proposes hierarchical genetic representations for neural architectures: six primitive operations (1x1 convolution, 3x3 depthwise/separable convolution, max/average pooling, identity) form low-level motifs that are recursively composed into higher-level motifs, with the top-level motif stacked into a full network. Search on CIFAR-10 (40K train/10K validation split) used asynchronous evolutionary search with tournament selection (5% of population), 200 GPU workers, and fitness averaged over 4 training runs of small models (c0=16, N=1) for 5000 steps (~1 hour per architecture on a P100). After 7000 evolution steps, the best architecture achieved 3.75%±0.12% CIFAR-10 test error at c0=64 (3.63%±0.10% at c0=128) and 20.3% top-1 / 5.2% top-5 error on ImageNet with 64M parameters; random search with 200 samples reached 4.04% in about an hour, showing the search space design contributes as much as the search algorithm.

## Practical use

Useful for concrete implementation details of hierarchical search spaces and asynchronous evolutionary search (mutation, diverse initialization, tournament selection, fitness variance handling), and as empirical evidence that search space design matters as much as the search algorithm.

## Evidence and limitations

Results are limited to image classification with the report's hardware setup (200 GPUs, 1.5 days of evolution); fitness estimation is sensitive to optimization variance and requires averaging 4 training runs. The 'best' claim is relative to evolutionary methods published at submission time, the report notes later work (Real et al., 2018) updated progress, and no weight inheritance was used.

[Source](https://arxiv.org/pdf/1711.00436)
