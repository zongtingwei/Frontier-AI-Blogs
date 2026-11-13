# Consistency Models: One-Step Image Generation, Diffusion Distillation, and Zero-Shot Editing

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/b36df36eb96abcad5ad67173952258c34f2ba0624c15acaaf38bebf855074043.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-05-31

The report introduces consistency models, which map points at different noise levels along the same probability-flow ordinary differential equation trajectory to a common starting point, use a boundary condition to prevent degenerate constant outputs, and generate samples in a single network forward pass, with optional alternating denoising and noise injection to improve quality through additional computation. Training follows either consistency distillation, which uses a pretrained diffusion model and numerical solver to construct adjacent points, or standalone consistency training, which applies shared Gaussian noise to the same real example without a pretrained teacher; exponential moving averages and stop-gradient operations stabilize the target network, and ablations support LPIPS perceptual distance and the Heun solver for distillation, with progressively more discretization steps and adjusted averaging coefficients for standalone training. Evaluations using FID and other metrics on CIFAR-10, ImageNet 64×64, and LSUN 256×256 show distilled one-step FIDs of 3.55 and 6.20 on the first two datasets, falling to 2.93 and 4.70 with two steps, and a standalone one-step CIFAR-10 FID of 8.70; a bedroom model also demonstrates inpainting, colorization, super-resolution, and stroke-guided editing without task-specific training, but these results do not establish broad superiority over multistep diffusion models or GANs.

## Practical use

The report provides an implementation reference for low-step image generation, comparing teacher distillation with standalone training and examining perceptual losses, solvers, target-network updates, and discretization schedules. Appendices provide theoretical derivations, training configurations, and zero-shot editing methods.

## Evidence and limitations

Evidence is confined to the listed image datasets, with no validation in audio, video, or clinical applications and editing assessed mainly through examples; one-step advantages apply to specific comparisons, while some multistep diffusion models and GANs achieve lower FID. Appendix experiments on continuous-time training use pretrained EDM initialization to stabilize optimization and must be distinguished from the main standalone experiments initialized randomly, while theoretical conclusions depend on assumptions including smoothness and error bounds.

[Source](https://arxiv.org/pdf/2303.01469)
