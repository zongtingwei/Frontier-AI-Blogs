---
article_id: b7bc2f204907ffdf4614
source_content_hash: e252014c3542d364d75aa30b2ee3418af9eb55624b65af0eb0a2bb41c65bc8b0
source_summary_hash: 0af4bb8f39ebeb15b217a472dab207b85bca0890affda91878e4d75fcf98a52b
generated_at: '2026-11-16T15:51:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Imagen 3 is preferred over other state-of-the-art (SOTA) models at
  the time of evaluation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: b9eced4aaafa9c62c93bd46e76ff00a11a3c874a8b60d5714d79d1216dfcb17e
---

# Imagen 3 Technical Report: Training and Evaluation of Google's Latent Diffusion Text-to-Image Model

Google's technical report on Imagen 3, a latent diffusion text-to-image model that generates 1024×1024 images by default with 2×/4×/8× upsampling. Training data went through multi-stage filtering (removing unsafe and AI-generated images, deduplication) and synthetic captions from multiple Gemini models were added for language diversity. Evaluation combined human and automated assessments covering overall preference, image-text alignment, visual appeal, detailed alignment (DOCCI, prompts averaging 136 words), and numeric reasoning (GeckoNum), collecting 366,569 ratings from 3,225 raters across 71 nationalities; Imagen 3 led DALL·E 3, Midjourney v6, SD3, and SDXL 1 on overall preference and alignment, led second place on DOCCI detailed alignment by +114 Elo with a 63% win rate, and achieved 58.6% GeckoNum counting accuracy (12 points above DALL·E 3), while Midjourney v6 led on visual appeal. The report also covers safety policies, fairness evaluation (perceived age, gender, Monk skin tone distributions), red-teaming, SynthID watermarking, and a December 2024 evaluation update for Imagen 3-002, which achieved the highest Elo on all three GenAI-Bench dimensions.

## Practical use

Useful for understanding systematic text-to-image evaluation methodology (side-by-side comparison converted to Elo, consistency checks between automatic metrics and human ratings, layered fairness and safety evaluation) and known T2I weaknesses (counting, scale, composition, and action prompts remain broadly difficult). The included Imagen 3 model card can serve as a reference template for enterprise model documentation.

## Evidence and limitations

Evaluation used 2024-era model versions and public endpoints of external models (some using author-released images), so performance may change with later versions and differ once integrated into products; Midjourney v6 led on visual appeal, the CLIP metric proved unreliable, and VQAScore and Gecko had limited ability to distinguish closely matched models. Fairness metrics rely on perceived-classification classifiers, absence of hazardous-capability evidence does not rule out all attack vectors, and the evaluation was organized by Google itself, making results vendor-reported.

[Source](https://arxiv.org/pdf/2408.07009)
