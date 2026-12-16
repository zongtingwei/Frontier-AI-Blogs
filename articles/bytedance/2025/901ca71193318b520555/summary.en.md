---
article_id: 901ca71193318b520555
source_content_hash: 08fe4ad9bbbba0b5a00ed1b80d9fe506feb8e816aaecd230334cbedd621960b2
source_summary_hash: ebe62e2aafe5d2a987686375badd007c7d45bc39cfb2807db1ab1040c7711ca5
generated_at: '2026-12-16T04:24:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Diffusion Adversarial Post-Training for One-Step Video Generation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:02+00:00'
  input_hash: c467da4f010b6e8ea6c1c52a519c1d6e50b7b630a434c9854b6d77cc6d9ae504
---

# APT: Diffusion Adversarial Post-Training for One-Step Video and Image Generation (ByteDance Seed technical report)

The report proposes Adversarial Post-Training (APT): instead of distilling from the diffusion model as a teacher, it starts from the pretrained text-to-video diffusion transformer Seaweed (MMDiT architecture) and performs adversarial training directly on real data. The generator is initialized via consistency distillation, and the discriminator, initialized from diffusion weights, adds cross-attention output heads at layers 16/26/36, ensembles across timesteps, and uses unnoised samples directly; an approximate R1 regularization (λ=100, σ=0.01 for images, σ=0.1 for video) prevents training collapse. The image phase trains 1024px images on 128–256 H100s, and the video phase trains 1280×720, 24fps, 2-second (49-frame) videos on 1024 H100s, with generator and discriminator both 8B parameters (~16B total). A user study (50,328 comparisons) shows one-step image generation beats the original 25-step diffusion model in visual fidelity (+37.2%) and ranks first in preference; one-step video beats the 25-step baseline (+10.4%), generating 2-second 720p video in 6.03s on a single H100, reaching real-time with 8 GPUs. The authors describe it as a proof of concept for the first single-step generation of 1280×720 24fps video.

## Practical use

Shows the stabilization design for large-scale GAN-style adversarial post-training (approximate R1, discriminator ensembling, multi-layer feature heads) with ablation evidence. The user-study preference scores, training configuration, and failure-case analyses serve as a reference for few-step video generation research.

## Evidence and limitations

Results are self-reported training data, and videos are only 2 seconds long. One-step generation is worse than the 25-step diffusion model in both structural integrity (−38.5% for video) and text alignment; weak text alignment is an inherent limitation, and attempts like CLIP losses failed. FID/CLIP automated metrics diverge sharply from human evaluation, and conclusions rest mainly on a small user study (96 custom prompts, 3 raters); the report calls itself a proof of concept with 2025-era results, not current availability.

[Source](https://arxiv.org/pdf/2501.08316)
