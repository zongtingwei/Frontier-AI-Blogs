---
article_id: 1b21f588257769536364
source_content_hash: 102a4178a0cc1e2e4e37d5a2d3e59e13132c638cd0ae2ef2a02118095ebf7afe
source_summary_hash: 06abe580b454281ab034b0890399cb46320274351b29ce732b2ad9e6b9656faf
generated_at: '2026-11-16T15:52:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: is a 4 billion (4B) parameter model that checks the safety of both
  synthetic and natural images against key categories
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:36+00:00'
  input_hash: 269321e61565e38fa5a4454ca3804ecfb9b72b1f1f97cfe046da198279262a8d
---

# ShieldGemma 2 Model Card

ShieldGemma 2 is a 4-billion-parameter image safety classifier instruction-tuned on the Gemma 3 4B IT checkpoint, judging whether synthetic or natural images violate a given safety policy. It takes an image plus policy-defining prompt instructions and outputs probabilities for 'Yes'/'No' tokens, with high 'Yes' scores indicating violations; both scores can be used for classification metrics and calibration. Suggested uses are as an input filter for vision-language models or an output filter for image generation systems, covering sexually explicit, dangerous, and violent content in English only; training data comes from a WebLI natural-image subset and internally generated synthetic images, filtered for CSAM, using TPUv5e, JAX, and ML Pathways. Internal benchmarks of roughly 500 examples per category (positive rates 39%/67%/32% for sexual/dangerous/violent) report ShieldGemma 2 at 87.6/89.7/88.6 (sexual), 95.6/91.9/93.7 (dangerous), and 80.3/90.4/85.0 (violent), compared against LlavaGuard 7B, GPT-4o mini, and Gemma-3-4B-IT, though the report does not name the metric these figures correspond to.

## Practical use

Serves as a reference for building image safety filters: it documents the input/output format (Yes/No token probabilities), the official prompt templates, default policy text for the three harm categories, and internal benchmark comparisons with similar-size open alternatives for model selection or reproducing evaluation setups.

## Evidence and limitations

Internal benchmarks were synthesized by Google's own data pipelines, and the report notes that content moderation benchmarks are limited, so training and evaluation data may not represent real-world scenarios; the model is highly sensitive to user-defined safety policy wording and may behave unpredictably on linguistic ambiguity and nuance. Table figures lack named metrics; external dataset evaluations appear only in later technical reports and are not included on this page, and the model is subject to Google's prohibited-use policy.

[Source](https://ai.google.dev/gemma/docs/shieldgemma/model_card_2)
