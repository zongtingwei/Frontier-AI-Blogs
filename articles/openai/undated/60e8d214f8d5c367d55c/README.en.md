# Glow: Generative Flow with Invertible 1×1 Convolutions—Technical Report

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/3c4225e4180c262be1512040d5525b3f935f67d1eedbc71b760ff5e500dad729.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces Glow, a flow-based generative model with a multiscale architecture whose flow steps combine actnorm, a per-channel affine normalization with data-dependent initialization, a learnable invertible 1×1 convolution whose determinant computation can be reduced to O(c) using LU decomposition, and an affine coupling layer. Glow achieved better bits per dimension than RealNVP on CIFAR-10, ImageNet at 32×32 and 64×64, and three LSUN subsets, including 3.35 versus 3.49 on CIFAR-10; ablations showed that invertible 1×1 convolutions reduced negative log-likelihood and accelerated convergence relative to fixed permutations and channel reversal, with only about 7% wall-clock overhead. On CelebA-HQ at 256×256, the model generated relatively realistic faces, supported linear latent-space interpolation, and enabled semantic editing using differences between mean latent vectors for binary attributes such as smiling, blond hair, young, and male; sampling a 256×256 image took about 130 ms on one 1080 Ti.

## Practical use

The report explains actnorm, invertible 1×1 convolutions, affine coupling, and their ablation evidence, providing a basis for reproducing or comparing image density estimation, latent interpolation, and attribute-editing experiments. The appendix supplies optimization hyperparameters and a concise Python implementation of invertible 1×1 convolutions.

## Evidence and limitations

Results reflect the benchmarks and settings reported in 2018; some qualitative experiments used 5-bit images, trading color fidelity for visual quality, and sampling below temperature 1 improved quality while changing the sampling distribution. High-resolution training required a minibatch of one per processing unit and gradient checkpointing because of memory limits, while post-training attribute editing depended on CelebA binary labels, so the results provide a reference rather than a guarantee of applicability elsewhere.

[Source](https://arxiv.org/pdf/1807.03039)
