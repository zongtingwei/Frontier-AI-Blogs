---
article_id: dd06445ec8a655e38217
source_content_hash: d84b9fd8f5a8cb759f588b5a07382cbc6135fd97ce01644d3cdbdeff29a234b5
source_summary_hash: 79eec045c2a668c241bb80e287addd87ab01f6f2b39a7d56d2a86e2343df7796
generated_at: '2026-11-13T15:28:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: achieving better samples than other likelihood models and nearing the
  performance of contemporary
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: af933c4b6d283fcbd6746a2ecd7ae4692419cf9f79944da2137419277b0f7e3f
---

# Implicit Generation and Modeling with Energy-Based Models: MCMC-Based Training of High-Dimensional EBMs (NeurIPS 2019 Technical Report)

The report proposes scalable training of energy-based models (EBMs) implemented with continuous neural networks: a ResNet parameterizes the energy function, Langevin dynamics supplies approximate negative samples, and training is stabilized with a sample replay buffer used for initialization with 95% probability, spectral normalization to constrain the Lipschitz constant, and L2 energy regularization. Evaluations on CIFAR-10, ImageNet32×32, ImageNet128×128, and robotic-hand trajectories yield unconditional single-model CIFAR-10 FID of 40.58 and Inception Score of 6.02, and conditional ImageNet32×32 FID of 14.31, outperforming likelihood models such as PixelCNN and PixelIQN but trailing SNGAN; the report states that no mode collapse occurred and demonstrates denoising, inpainting, and compositional generation by summing multiple models' energies. Other results include mean OOD-classification AUROC of 0.62 versus PixelCNN++'s 0.47, 49.6% adversarially robust CIFAR-10 classification without adversarial training and performance above Madry et al.'s then-state-of-the-art result for L∞ perturbations greater than 13, 64.99% accuracy on Split MNIST continual learning, and robotic-hand multistep trajectory prediction with unconditional Fréchet distance of 5.96 versus 33.28 for a fully connected network.

## Practical use

The report explains EBM training techniques for high-dimensional continuous images and trajectories—including replay buffers, spectral normalization, step sizes, and noise settings—and compares them with likelihood models and GANs. Appendix accounts of failed approaches, such as normalization layers impairing sampling and unstable HMC, directly inform replication, while OOD detection and compositional-generation experiments provide baseline setups.

## Evidence and limitations

The authors report that AIS estimation of the partition function is infeasible for high-dimensional images, with a large gap persisting even at 300,000 chains, so likelihood is only bounded; slow unconditional CIFAR-10 mode exploration requires sampling with an ensemble of ten historical models, ImageNet128×128 training does not reach convergence because of compute limits, and generating 50,000 CIFAR-10 images costs three GPU-hours. Langevin dynamics can converge to artificially high Inception Score extrema, leading the authors to recommend relying primarily on FID; adversarial-robustness and continual-learning results depend on specific PGD and Split MNIST benchmark settings, and all conclusions remain confined to the report's contemporary experimental setups.

[Source](https://arxiv.org/pdf/1903.08689)
