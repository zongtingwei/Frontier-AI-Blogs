---
article_id: 277eef8cc57f40ab7506
source_content_hash: c8a27b9877f5c218ad293ad0eb335b92399d6cefb1144c05e7121ccac2457750
source_summary_hash: e9f09cea998668c9c22b7aa3b319005893128101b7c93808ec7e6630db4bd7af
generated_at: '2026-11-19T05:33:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "state-of-the-art convolutional networks for image classification trained\
  \ with stochastic gradient methods easily fit a ran-\n                         \
  \                             dom labeling of the training data"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:16+00:00'
  input_hash: bc24cc40aa17bb343d27fdcc39358350ddb69f0fb6c90170c0f069512968e4e0
---

# Understanding Deep Learning Requires Rethinking Generalization

Through randomization tests, the report shows deep networks fit random labels: replacing true labels with random ones on CIFAR10 and ImageNet ILSVRC 2012, architectures like Inception, AlexNet, and MLP still reach ~100% training accuracy via SGD (Inception V3 achieves 95.20% top-1 training accuracy on 1000 random ImageNet classes), and even perfectly fit shuffled pixels and Gaussian noise. As label noise rises from 0 to 1, test (generalization) error climbs toward 90%—chance level on CIFAR10. The report shows explicit regularization (data augmentation, weight decay, dropout) is neither necessary nor sufficient for generalization: disabling all regularizers on ImageNet Inception V3 only drops top-1 test accuracy from 77.84% to 59.80%, far above 0.1% chance. Theoretically, it constructs a two-layer ReLU network with only 2n+d parameters expressing arbitrary labels on n samples. It argues VC dimension, Rademacher complexity, and uniform stability cannot explain these findings, and notes via linear models and kernels that SGD implicitly favors minimum-norm solutions (unpreprocessed kernel method gets 1.2% test error on MNIST), but minimum norm itself does not predict generalization.

## Practical use

Useful for understanding the classic experimental design (random label/pixel tests) and finite-sample expressivity constructions behind the deep learning generalization problem; provides concrete arguments and numbers on the limits of traditional complexity measures; the randomization test serves as a reusable paradigm for assessing effective model capacity.

## Evidence and limitations

Conclusions rest on specific architectures and settings (Inception, AlexNet, MLP on CIFAR10, MNIST, ImageNet ILSVRC 2012) without hyperparameter tuning for random labels; AlexNet with weight decay fails to converge on random labels. The SGD implicit-regularization analysis is limited to linear models and kernel methods, does not explain generalization differences across architectures, and offers no precise formal measure explaining large-network generalization.

[Source](https://arxiv.org/pdf/1611.03530)
