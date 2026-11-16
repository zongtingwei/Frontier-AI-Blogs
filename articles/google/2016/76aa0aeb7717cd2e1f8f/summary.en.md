---
article_id: 76aa0aeb7717cd2e1f8f
source_content_hash: 40d7400c96ad597d7d0adfa279c9fa8bec987548e330f4938a51659a569de669
source_summary_hash: 3f6b5bff9ef9acef6d83d16d44a8f780073ac244bf104190ac1a079f76845d8e
generated_at: '2026-11-16T15:51:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our learned algorithms, implemented by LSTMs, outperform generic, hand-designed
  competitors on the tasks for which
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 1dfb18f7b07ce2ec64b878b34e08638c88a9cc244d32453030705500deb61435
---

# Learning to learn by gradient descent by gradient descent: a technical report on using an LSTM to learn optimization algorithms

The report frames optimizer design itself as a learning problem: a two-layer LSTM (20 hidden units per layer) serves as a learnable update rule (LSTM optimizer) that operates coordinate-wise with shared weights, trained with truncated BPTT and ADAM on a weighted sum of losses along optimization trajectories. Training assumes gradients of the optimizee do not depend on optimizer parameters to avoid second derivatives, and uses gradient preprocessing with log compression. On 10-dimensional random quadratic functions, the learned optimizer clearly outperforms SGD, RMSprop, ADAM, and NAG; on a small MNIST MLP it also substantially beats baselines and generalizes to different hidden-unit counts (20→40), layer counts (1→2), and longer horizons (100→200 steps), but transfer to ReLU activations fails. In CIFAR-10 convolutional experiments using two coordinate-wise LSTMs (for fully connected and convolutional parameters), it converges faster than baselines on CIFAR-10, CIFAR-5, and CIFAR-2, and an optimizer trained on a label subset transfers to the full dataset. In a Neural Art experiment, an optimizer trained only at 64x64 resolution on a single style generalizes to 128x128 resolution and new styles/content, outperforming standard optimizers. Appendix D proposes NTM-BFGS architectures with global averaging cells (GAC) and external memory that can in principle emulate (L-)BFGS, but these extensions were not used in the main CIFAR experiments.

## Practical use

Helps ML researchers understand the original setup of the 'learned optimizer' meta-learning idea, its training tricks (gradient preprocessing, trajectory-weighted objectives, early stopping against overfitting), and the limits of transfer, serving as a foundational reference for later learned-optimizer research.

## Evidence and limitations

Results reflect experiments of the time: the learned optimizer only wins on problems similar to the training distribution and fails when the activation changes (sigmoid→ReLU); baselines only had learning rates tuned with other settings left at defaults; training the learned optimizer is itself expensive; the GAC and NTM-BFGS architectures in the appendix are theoretical extensions not validated in the main experiments.

[Source](https://arxiv.org/pdf/1606.04474)
