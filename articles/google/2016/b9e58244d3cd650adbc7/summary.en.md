---
article_id: b9e58244d3cd650adbc7
source_content_hash: cbfb2a83807691d1f9f4c05ab202b9a25a9fe0090089a2c440cf81e0cc2f3c42
source_summary_hash: 9d733f42eaafb98cbbd9294d33e5cb160e735ecc9ee764b0ce6a5d70bb3dcdc7
generated_at: '2026-11-16T11:12:17+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: This is achieved by using a model to approximate error gradients
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:17+00:00'
  input_hash: a788902a285b2e8aa1378ead8d96b7f27bc02d70fd17d1e647a0ed29ab86f482
---

# Decoupling Neural Network Training with Synthetic Gradients

The blog introduces Decoupled Neural Interfaces (DNI), which use models that predict error gradients from local activations so modules need not wait for full backpropagation before updating, enabling asynchronous and distributed training. In the paper's experiments, a CIFAR-10 convolutional network decoupled at every layer matched backpropagation accuracy. On Penn Treebank character prediction, an eight-step DNI RNN captured the long-term dependency of a 40-step model, with the official report stating it trained twice as fast in both data and wall-clock time on a desktop with one GPU.

## Practical use

It is relevant to training bottlenecks in modular networks, truncated BPTT, and hierarchical RNNs, and to assessing lightweight gradient predictors as a way to make updates independent.

## Evidence and limitations

DNI does not eliminate true gradient information; it propagates more slowly through synthetic-gradient model losses. The findings concern specific tasks and configurations in the paper and do not guarantee equal accuracy or speedups for every architecture.

[Source](https://deepmind.google/blog/decoupled-neural-interfaces-using-synthetic-gradients)
