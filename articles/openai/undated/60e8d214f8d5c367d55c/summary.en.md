---
article_id: 60e8d214f8d5c367d55c
source_content_hash: 2ce52974b1cb9e7dccaba4f8838dae09b589bec1190ba172c4e9b6e656960d4b
source_summary_hash: 2fae7921281abbe59d00ee78242bca4c1a8698bfb40e7978142c08ad4abac045
generated_at: '2026-11-13T15:31:31+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: a simple type of generative flow using an invertible 1 × 1 convolution
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: da944b29b0f0af039e39751cd3870104c443d6df835615513036e511c6d0788f
---

# Glow: Generative Flow with Invertible 1×1 Convolutions—Technical Report

The report introduces Glow, a flow-based generative model with a multiscale architecture whose flow steps combine actnorm, a per-channel affine normalization with data-dependent initialization, a learnable invertible 1×1 convolution whose determinant computation can be reduced to O(c) using LU decomposition, and an affine coupling layer. Glow achieved better bits per dimension than RealNVP on CIFAR-10, ImageNet at 32×32 and 64×64, and three LSUN subsets, including 3.35 versus 3.49 on CIFAR-10; ablations showed that invertible 1×1 convolutions reduced negative log-likelihood and accelerated convergence relative to fixed permutations and channel reversal, with only about 7% wall-clock overhead. On CelebA-HQ at 256×256, the model generated relatively realistic faces, supported linear latent-space interpolation, and enabled semantic editing using differences between mean latent vectors for binary attributes such as smiling, blond hair, young, and male; sampling a 256×256 image took about 130 ms on one 1080 Ti.

## Practical use

The report explains actnorm, invertible 1×1 convolutions, affine coupling, and their ablation evidence, providing a basis for reproducing or comparing image density estimation, latent interpolation, and attribute-editing experiments. The appendix supplies optimization hyperparameters and a concise Python implementation of invertible 1×1 convolutions.

## Evidence and limitations

Results reflect the benchmarks and settings reported in 2018; some qualitative experiments used 5-bit images, trading color fidelity for visual quality, and sampling below temperature 1 improved quality while changing the sampling distribution. High-resolution training required a minibatch of one per processing unit and gradient checkpointing because of memory limits, while post-training attribute editing depended on CelebA binary labels, so the results provide a reference rather than a guarantee of applicability elsewhere.

[Source](https://arxiv.org/pdf/1807.03039)
