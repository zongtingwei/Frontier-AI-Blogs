# Reconstructing Training Data with Informed Adversaries

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/275e1350e9fba1ce24fb4584339c54e1d865d98e1a83f6b0954b6dbfc09c7407.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-04-25

The report proposes an 'informed adversary' threat model where the attacker knows all training data except the target point and has white-box access to the released model. For convex models (linear, ridge, logistic regression) it gives closed-form reconstruction attacks; for neural networks it trains a reconstruction network (RecoNN) that maps model weights to the target data point, reconstructing high-fidelity MNIST and CIFAR-10 training images with average MSE of 0.0089 and 0.0049 on 1K test targets, below nearest-neighbor oracle baselines of 0.0232 and 0.0291. Experiments examine factors affecting success: black-box logits-only attacks approach white-box performance, attacks fail without knowledge of model initialization, ReLU-activated models are harder to attack, and unknown training epochs cause clear CIFAR-10 reconstruction failure after roughly 240-250 epochs. On mitigation, experiments show DP-GD/DP-SGD with large epsilon (about 100 to 10^6) suppresses reconstruction with almost no test accuracy loss; theoretically it defines reconstruction robustness (ReRo), proves RDP mechanisms imply ReRo, and shows epsilon=o(d) DP suffices to prevent reconstruction in high-dimensional settings with large prior uncertainty.

## Practical use

Model developers can use RecoNN-style attacks to assess per-training-point memorization and reconstruction risk in released models; the ReRo-DP analysis helps choose differential privacy parameters, indicating epsilon far larger than what membership inference protection requires may still prevent reconstruction; appendix experiments on initialization randomness, activation functions, and training epochs can guide training pipeline design to reduce memorization.

## Evidence and limitations

The threat model is extreme (the attacker knows all training data except the target), and attacks are costly (one shadow model per target; CIFAR-10 RecoNN has 226M parameters), with the report noting real attackers may struggle to exploit it. Experiments cover only MNIST/CIFAR-10 models up to 100K parameters, larger models are untested, the no-random-initialization failure claim rests on indirect membership-inference evidence, and the DP mitigation depends on assumptions like prior uncertainty that the report says need verification in specific applications.

[Source](https://arxiv.org/pdf/2201.04845)
