---
article_id: 5a947d5726be99ccd04e
source_content_hash: de2d44f4546072bba89f2c739936d24808fb3eba2d97b3f008cf5f583c54e8bc
source_summary_hash: 3e0deefe8ee6568df9c3092f622cd278779726c5245686b67d2d3f5e4a32f743
generated_at: '2026-11-16T15:50:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sobolev Training exploits this property, and tries to match not only
  the output
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: c0294c7ba2fc241d6de0b03ddb1356266dd96c3e328a4f49d7d2fe35b0c310cf
---

# Sobolev Training for Neural Networks

This DeepMind technical report proposes Sobolev Training (ST), which trains neural networks to match not only the target function's values but also its first (and higher-order) derivatives with respect to the inputs, encoding extra information about the target into model parameters to improve accuracy, generalization, and data efficiency. Theoretically, the report proves that single-hidden-layer ReLU (or leaky ReLU) networks are universal approximators in Sobolev space S1 and that derivative supervision reduces sample complexity; for multivariate targets, projections of the Jacobian onto random vectors on the unit sphere provide a stochastic approximation to control compute cost. Experiments cover three areas: (1) regression on classical optimization benchmarks—test error is several orders of magnitude lower than standard training on six of seven benchmarks, with the high-frequency Ackley function an exception at low data volumes; (2) Atari policy distillation (Pong, Breakout, Space Invaders, distilling A3C teachers into smaller networks)—Sobolev-distilled policies show markedly lower action-prediction error and KL divergence from the target policy, with larger gaps at low data volumes; (3) synthetic gradients training—CIFAR-10 with a three-module split reaches 93.5% top-1 (direct SG 79.2%, critic 93.2%), and ImageNet ResNet50 with a four-way split reaches 87.4% top-5 (conventional critic 86.9%, no backprop 38.0%), which the report claims is the first training of a large-scale ImageNet model with synthetic gradients.

## Practical use

The training objective can be directly applied in settings where target derivatives are available, such as model distillation, network compression, policy distillation, and synthetic gradients; the report provides theoretical arguments, a stochastic projection approximation avoiding large Jacobian computation, and reproduction details (architectures, hyperparameters) for CIFAR-10 and ImageNet in supplementary material, helping assess the cost-benefit of adding derivative supervision to one's own tasks.

## Evidence and limitations

The method requires access to the target function's derivatives during training (e.g., when the target is itself a neural network); for targets with only input-output pairs, such as physical processes, finite-difference approximations may introduce additional error. High-frequency functions (e.g., Ackley) perform poorly at low data volumes; synthetic gradient experiments used learning rates and annealing schedules tuned for backprop baselines rather than optimized for decoupled training, and evaluations were based on 2017-era TensorFlow/Sonnet implementations and chosen architectures, so results do not necessarily generalize to other architectures or tasks.

[Source](https://arxiv.org/pdf/1706.04859)
