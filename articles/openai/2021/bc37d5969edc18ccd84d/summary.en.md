---
article_id: bc37d5969edc18ccd84d
source_content_hash: f4ef8212911d7d7a2340c83076ea9e36a18722064bf3068c7e020a93c90abca7
source_summary_hash: 344a7210133a69379335c016720f509a033a12e2f61a2b771dae3ee28712ea42
generated_at: '2026-12-11T03:02:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: CLIP can be applied to any visual classification benchmark by simply
  providing the names of the visual categories
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:03:28+00:00'
  input_hash: e76fd5e0d25a8d4cdf0f6b7ff4537a549a7e864c1ca805e124cf2e314d4b686b
---

# CLIP: Connecting text and images

OpenAI's blog introduces CLIP (Contrastive Language-Image Pre-training), trained on internet image-text pairs with a contrastive objective: selecting the matching caption from 32,768 randomly sampled texts for a given image. The model applies zero-shot to over 30 datasets (fine-grained classification, geolocation, video action recognition, OCR), matches ResNet-50 performance on ImageNet zero-shot without using its 1.28M labeled samples, and narrows the robustness gap by up to 75%. The blog reports weaknesses in counting, fine-grained classification (car models, flower varieties), and MNIST digits (only 88% accuracy), sensitivity to prompt wording, plus discussion of bias from category design and privacy risks around celebrity recognition.

## Practical use

Readers learn CLIP's training objective, algorithmic efficiency (the contrastive objective is roughly 4-10x more efficient than image-to-caption methods on zero-shot ImageNet, with Vision Transformer adding 3x compute efficiency), zero-shot usage, and known limitations and bias risks - useful for assessing the capability boundaries of image-text pretrained models.

## Evidence and limitations

The content is OpenAI's self-reported model evaluation results, not an independent reproduction; the blog explicitly lists failure cases (abstract tasks, very fine-grained classification, out-of-distribution images), and celebrity recognition performance falls below production-grade models. Data is current as of the blog's publication and does not reflect later versions.

[Source](https://openai.com/index/clip)
