---
article_id: c129e904a22d86f9e0a4
source_content_hash: c6d5251fae1f27ffeaf3d346e25ee79ac01ff4a7503d5648e87f90d17957dcf1
source_summary_hash: 785da70a37bc179f23a5a5bb0a6a059c7fa3ece43ab8a1502345076c76132176
generated_at: '2026-11-13T15:45:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: In all distillation experiments, we initialized the consistency model
  with pre-trained EDM weights.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 0026e6916d27c1fdfdd6f79a7a6f991af4221b5be7fa0f4fcbffcd922c9be260
---

# Consistency Models: One-Step Image Generation, Diffusion Distillation, and Zero-Shot Editing

The report introduces consistency models, which map points at different noise levels along the same probability-flow ordinary differential equation trajectory to a common starting point, use a boundary condition to prevent degenerate constant outputs, and generate samples in a single network forward pass, with optional alternating denoising and noise injection to improve quality through additional computation. Training follows either consistency distillation, which uses a pretrained diffusion model and numerical solver to construct adjacent points, or standalone consistency training, which applies shared Gaussian noise to the same real example without a pretrained teacher; exponential moving averages and stop-gradient operations stabilize the target network, and ablations support LPIPS perceptual distance and the Heun solver for distillation, with progressively more discretization steps and adjusted averaging coefficients for standalone training. Evaluations using FID and other metrics on CIFAR-10, ImageNet 64×64, and LSUN 256×256 show distilled one-step FIDs of 3.55 and 6.20 on the first two datasets, falling to 2.93 and 4.70 with two steps, and a standalone one-step CIFAR-10 FID of 8.70; a bedroom model also demonstrates inpainting, colorization, super-resolution, and stroke-guided editing without task-specific training, but these results do not establish broad superiority over multistep diffusion models or GANs.

## Practical use

The report provides an implementation reference for low-step image generation, comparing teacher distillation with standalone training and examining perceptual losses, solvers, target-network updates, and discretization schedules. Appendices provide theoretical derivations, training configurations, and zero-shot editing methods.

## Evidence and limitations

Evidence is confined to the listed image datasets, with no validation in audio, video, or clinical applications and editing assessed mainly through examples; one-step advantages apply to specific comparisons, while some multistep diffusion models and GANs achieve lower FID. Appendix experiments on continuous-time training use pretrained EDM initialization to stabilize optimization and must be distinguished from the main standalone experiments initialized randomly, while theoretical conclusions depend on assumptions including smoothness and error bounds.

[Source](https://arxiv.org/pdf/2303.01469)
