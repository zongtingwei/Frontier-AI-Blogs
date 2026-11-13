# Learning Sparse Neural Networks During Training through L0 Regularization

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/604b978bb12d7d5f07c6188df091f32efc28319b06d14b8e54dba013d25abfb8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-06-22

The report proposes an L0 regularization method amenable to stochastic gradient optimization: nonnegative stochastic gates control whether weights participate in computation, the nonzero-parameter penalty becomes a sum of gate activation probabilities, and stretching a binary concrete distribution followed by a hard-sigmoid produces a hard concrete distribution with exact zeros and ones alongside a reparameterizable continuous component. Gate parameters and network weights are trained jointly, shared gates induce neuron- or convolutional-feature-map-level sparsity, and L2 regularization can be combined with the method; on MNIST, one LeNet setting yields a 20-25-45-462 architecture with 0.9% test error, while layer-specific penalties yield 9-18-65-25 with 1.0% error. In CIFAR experiments, WRN-28-10 trained for 200 epochs with smaller penalties achieves median test errors across five runs of 3.83% and 18.75%, slightly below the cited dropout baselines of 3.89% and 18.85%; larger penalties increase sparsity with slightly higher error, and reductions in expected floating-point operations suggest computational savings without measured training-time speedups.

## Practical use

The method provides a reference for jointly learning network structure and weights during training, especially for neuron and channel pruning. Experiments with layer-specific penalties also show why parameter-storage reductions and computational savings should be evaluated separately.

## Evidence and limitations

Validation focuses on MNIST, CIFAR, and selected networks, so results cannot be directly generalized to other architectures or tasks, and optimization uses a surrogate for the original discrete problem. CIFAR baselines come from prior literature, no significance conclusion is provided for the small error improvements, and lower expected FLOPs do not establish actual hardware speedups.

[Source](https://arxiv.org/pdf/1712.01312)
