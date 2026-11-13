---
article_id: 881e2c9b2b45b7a47b65
source_content_hash: afaf914e90bc6d6df94688d22e191f4f1e7d4d1a4ba5cf878ffde41986c7d455
source_summary_hash: a160f552c1ee2cc4a845cff9c7d70fe19a2f40cb27077c50d586f8d49cbaf593
generated_at: '2026-11-13T15:53:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'We propose a practical method for L0 norm regularization for neural
  networks:'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 0ee5e7f44a24c138eaf90c30af491a71019288fbb7178bbb51066a5d114b5ca3
---

# Learning Sparse Neural Networks During Training through L0 Regularization

The report proposes an L0 regularization method amenable to stochastic gradient optimization: nonnegative stochastic gates control whether weights participate in computation, the nonzero-parameter penalty becomes a sum of gate activation probabilities, and stretching a binary concrete distribution followed by a hard-sigmoid produces a hard concrete distribution with exact zeros and ones alongside a reparameterizable continuous component. Gate parameters and network weights are trained jointly, shared gates induce neuron- or convolutional-feature-map-level sparsity, and L2 regularization can be combined with the method; on MNIST, one LeNet setting yields a 20-25-45-462 architecture with 0.9% test error, while layer-specific penalties yield 9-18-65-25 with 1.0% error. In CIFAR experiments, WRN-28-10 trained for 200 epochs with smaller penalties achieves median test errors across five runs of 3.83% and 18.75%, slightly below the cited dropout baselines of 3.89% and 18.85%; larger penalties increase sparsity with slightly higher error, and reductions in expected floating-point operations suggest computational savings without measured training-time speedups.

## Practical use

The method provides a reference for jointly learning network structure and weights during training, especially for neuron and channel pruning. Experiments with layer-specific penalties also show why parameter-storage reductions and computational savings should be evaluated separately.

## Evidence and limitations

Validation focuses on MNIST, CIFAR, and selected networks, so results cannot be directly generalized to other architectures or tasks, and optimization uses a surrogate for the original discrete problem. CIFAR baselines come from prior literature, no significance conclusion is provided for the small error improvements, and lower expected FLOPs do not establish actual hardware speedups.

[Source](https://arxiv.org/pdf/1712.01312)
