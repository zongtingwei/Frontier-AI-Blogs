# Understanding Deep Learning Requires Rethinking Generalization

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/a71f1294a021cebc6939ec977fc073b6d7b4f183950eba761ec55364d30b729f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Through randomization tests, the report shows deep networks fit random labels: replacing true labels with random ones on CIFAR10 and ImageNet ILSVRC 2012, architectures like Inception, AlexNet, and MLP still reach ~100% training accuracy via SGD (Inception V3 achieves 95.20% top-1 training accuracy on 1000 random ImageNet classes), and even perfectly fit shuffled pixels and Gaussian noise. As label noise rises from 0 to 1, test (generalization) error climbs toward 90%—chance level on CIFAR10. The report shows explicit regularization (data augmentation, weight decay, dropout) is neither necessary nor sufficient for generalization: disabling all regularizers on ImageNet Inception V3 only drops top-1 test accuracy from 77.84% to 59.80%, far above 0.1% chance. Theoretically, it constructs a two-layer ReLU network with only 2n+d parameters expressing arbitrary labels on n samples. It argues VC dimension, Rademacher complexity, and uniform stability cannot explain these findings, and notes via linear models and kernels that SGD implicitly favors minimum-norm solutions (unpreprocessed kernel method gets 1.2% test error on MNIST), but minimum norm itself does not predict generalization.

## Practical use

Useful for understanding the classic experimental design (random label/pixel tests) and finite-sample expressivity constructions behind the deep learning generalization problem; provides concrete arguments and numbers on the limits of traditional complexity measures; the randomization test serves as a reusable paradigm for assessing effective model capacity.

## Evidence and limitations

Conclusions rest on specific architectures and settings (Inception, AlexNet, MLP on CIFAR10, MNIST, ImageNet ILSVRC 2012) without hyperparameter tuning for random labels; AlexNet with weight decay fails to converge on random labels. The SGD implicit-regularization analysis is limited to linear models and kernel methods, does not explain generalization differences across architectures, and offers no precise formal measure explaining large-network generalization.

[Source](https://arxiv.org/pdf/1611.03530)
