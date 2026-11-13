---
article_id: 761e685eac3e57a5db36
source_content_hash: 241c8f4f952282fcce5f8fac40fa57f645f4f81ee5c631f3eb8a5de62addbd49
source_summary_hash: 65abcaa6c9e12922b176be090a07cf87581f9e5e07c377d7c7bf55b1b8ec47d9
generated_at: '2026-11-13T15:45:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We do not perform any CLIP reranking or cherry-picking for GLIDE.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 53ec3b1774fc121a385effac3f0683677aa832072f5450cd146108584a561eee
---

# GLIDE: Photorealistic Image Generation and Editing with Text-Guided Diffusion

The report studies text-conditioned diffusion generation and local image editing, using a 3.5-billion-parameter base model to generate 64×64 images and a 1.5-billion-parameter upsampler to reach 256×256, comparing noise-aware CLIP guidance with classifier-free guidance, which learns unconditional predictions by randomly dropping 20% of text conditions during fine-tuning, and adding preserved image regions and masks as inputs for inpainting fine-tuning. Automatic metrics and paired human comparisons showed that reviewers preferred classifier-free guidance for photorealism and text alignment despite the opposite trend in CLIP scores; against DALL-E sampling at temperature 0.85 and reranking 256 candidates, GLIDE without reranking won 87% and 69% of the respective human comparisons, with zero-shot MS-COCO FID of 12.24, or 12.89 after removing validation images similar to training images. Editing examples showed inpainting consistent with surrounding lighting, shadows, and style, but complex unusual concepts still caused failures; at the time, the report released only a 300-million-parameter model trained on filtered data and related components, and red-team testing still found bias and limitations of safeguards when models were combined.

## Practical use

The report provides methods for comparing diffusion-guidance strategies, designing text-conditioned inpainting models, and organizing human and automatic evaluations. The disagreement between CLIP scores and human judgments helps assess whether a single similarity metric adequately represents generation quality.

## Evidence and limitations

The main quantitative evidence comes from MS-COCO prompts and specified sampling settings, with different guidance scales used for optimal FID and human evaluation and image-cropping procedures differing from some prior work; editing evidence consists mainly of examples, some inpainting outputs ignore the text, and the unoptimized model took about 15 seconds per image on one A100. The publicly released filtered model is not equivalent to the full model, and limited red-team tests and checks for training-image reproduction do not establish that risks were eliminated.

[Source](https://arxiv.org/pdf/2112.10741)
