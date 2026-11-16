# Sobolev Training for Neural Networks

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/02fcb348b03b52c17e0b1c2846bf3bf62e28d491dc62776471189f7d5412fceb.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-07-26

This DeepMind technical report proposes Sobolev Training (ST), which trains neural networks to match not only the target function's values but also its first (and higher-order) derivatives with respect to the inputs, encoding extra information about the target into model parameters to improve accuracy, generalization, and data efficiency. Theoretically, the report proves that single-hidden-layer ReLU (or leaky ReLU) networks are universal approximators in Sobolev space S1 and that derivative supervision reduces sample complexity; for multivariate targets, projections of the Jacobian onto random vectors on the unit sphere provide a stochastic approximation to control compute cost. Experiments cover three areas: (1) regression on classical optimization benchmarks—test error is several orders of magnitude lower than standard training on six of seven benchmarks, with the high-frequency Ackley function an exception at low data volumes; (2) Atari policy distillation (Pong, Breakout, Space Invaders, distilling A3C teachers into smaller networks)—Sobolev-distilled policies show markedly lower action-prediction error and KL divergence from the target policy, with larger gaps at low data volumes; (3) synthetic gradients training—CIFAR-10 with a three-module split reaches 93.5% top-1 (direct SG 79.2%, critic 93.2%), and ImageNet ResNet50 with a four-way split reaches 87.4% top-5 (conventional critic 86.9%, no backprop 38.0%), which the report claims is the first training of a large-scale ImageNet model with synthetic gradients.

## Practical use

The training objective can be directly applied in settings where target derivatives are available, such as model distillation, network compression, policy distillation, and synthetic gradients; the report provides theoretical arguments, a stochastic projection approximation avoiding large Jacobian computation, and reproduction details (architectures, hyperparameters) for CIFAR-10 and ImageNet in supplementary material, helping assess the cost-benefit of adding derivative supervision to one's own tasks.

## Evidence and limitations

The method requires access to the target function's derivatives during training (e.g., when the target is itself a neural network); for targets with only input-output pairs, such as physical processes, finite-difference approximations may introduce additional error. High-frequency functions (e.g., Ackley) perform poorly at low data volumes; synthetic gradient experiments used learning rates and annealing schedules tuned for backprop baselines rather than optimized for decoupled training, and evaluations were based on 2017-era TensorFlow/Sonnet implementations and chosen architectures, so results do not necessarily generalize to other architectures or tasks.

[Source](https://arxiv.org/pdf/1706.04859)
