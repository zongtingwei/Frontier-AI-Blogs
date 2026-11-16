# Learning to learn by gradient descent by gradient descent: a technical report on using an LSTM to learn optimization algorithms

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ebeda654574bb69a345ab953e0f163e06f077b70892e2b79444580fae86270ba.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-11-30

The report frames optimizer design itself as a learning problem: a two-layer LSTM (20 hidden units per layer) serves as a learnable update rule (LSTM optimizer) that operates coordinate-wise with shared weights, trained with truncated BPTT and ADAM on a weighted sum of losses along optimization trajectories. Training assumes gradients of the optimizee do not depend on optimizer parameters to avoid second derivatives, and uses gradient preprocessing with log compression. On 10-dimensional random quadratic functions, the learned optimizer clearly outperforms SGD, RMSprop, ADAM, and NAG; on a small MNIST MLP it also substantially beats baselines and generalizes to different hidden-unit counts (20→40), layer counts (1→2), and longer horizons (100→200 steps), but transfer to ReLU activations fails. In CIFAR-10 convolutional experiments using two coordinate-wise LSTMs (for fully connected and convolutional parameters), it converges faster than baselines on CIFAR-10, CIFAR-5, and CIFAR-2, and an optimizer trained on a label subset transfers to the full dataset. In a Neural Art experiment, an optimizer trained only at 64x64 resolution on a single style generalizes to 128x128 resolution and new styles/content, outperforming standard optimizers. Appendix D proposes NTM-BFGS architectures with global averaging cells (GAC) and external memory that can in principle emulate (L-)BFGS, but these extensions were not used in the main CIFAR experiments.

## Practical use

Helps ML researchers understand the original setup of the 'learned optimizer' meta-learning idea, its training tricks (gradient preprocessing, trajectory-weighted objectives, early stopping against overfitting), and the limits of transfer, serving as a foundational reference for later learned-optimizer research.

## Evidence and limitations

Results reflect experiments of the time: the learned optimizer only wins on problems similar to the training distribution and fails when the activation changes (sigmoid→ReLU); baselines only had learning rates tuned with other settings left at defaults; training the learned optimizer is itself expensive; the GAC and NTM-BFGS architectures in the appendix are theoretical extensions not validated in the main experiments.

[Source](https://arxiv.org/pdf/1606.04474)
