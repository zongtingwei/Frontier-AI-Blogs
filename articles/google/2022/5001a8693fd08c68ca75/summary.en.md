---
article_id: 5001a8693fd08c68ca75
source_content_hash: adbc8202552453dcd7ded0f90e1fdea731987f1a73750062b064d4c6f67e8093
source_summary_hash: 2a09991393d1103baaf10136cc50d82d7919eb76c411165bbcd19a93849694c2
generated_at: '2026-11-16T15:50:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: observe an average reconstruction MSE of 0.0089 (MNIST)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T16:00:41+00:00'
  input_hash: def0f180f4f6b84f08e1d6b746f5ab49a8e735840dc6a25d07748cab02c0143a
---

# Reconstructing Training Data with Informed Adversaries

The report proposes an 'informed adversary' threat model where the attacker knows all training data except the target point and has white-box access to the released model. For convex models (linear, ridge, logistic regression) it gives closed-form reconstruction attacks; for neural networks it trains a reconstruction network (RecoNN) that maps model weights to the target data point, reconstructing high-fidelity MNIST and CIFAR-10 training images with average MSE of 0.0089 and 0.0049 on 1K test targets, below nearest-neighbor oracle baselines of 0.0232 and 0.0291. Experiments examine factors affecting success: black-box logits-only attacks approach white-box performance, attacks fail without knowledge of model initialization, ReLU-activated models are harder to attack, and unknown training epochs cause clear CIFAR-10 reconstruction failure after roughly 240-250 epochs. On mitigation, experiments show DP-GD/DP-SGD with large epsilon (about 100 to 10^6) suppresses reconstruction with almost no test accuracy loss; theoretically it defines reconstruction robustness (ReRo), proves RDP mechanisms imply ReRo, and shows epsilon=o(d) DP suffices to prevent reconstruction in high-dimensional settings with large prior uncertainty.

## Practical use

Model developers can use RecoNN-style attacks to assess per-training-point memorization and reconstruction risk in released models; the ReRo-DP analysis helps choose differential privacy parameters, indicating epsilon far larger than what membership inference protection requires may still prevent reconstruction; appendix experiments on initialization randomness, activation functions, and training epochs can guide training pipeline design to reduce memorization.

## Evidence and limitations

The threat model is extreme (the attacker knows all training data except the target), and attacks are costly (one shadow model per target; CIFAR-10 RecoNN has 226M parameters), with the report noting real attackers may struggle to exploit it. Experiments cover only MNIST/CIFAR-10 models up to 100K parameters, larger models are untested, the no-random-initialization failure claim rests on indirect membership-inference evidence, and the DP mitigation depends on assumptions like prior uncertainty that the report says need verification in specific applications.

[Source](https://arxiv.org/pdf/2201.04845)
