---
article_id: 76462d17ad9454ee7c16
source_content_hash: af8d1463cfc39d971f7554bed3af2a0c08d925e422d00073b7ac47be3bb8c57e
source_summary_hash: 89e980f9d0a9c6454de221ad147694e6cfb7a2a2f60cfb484124e6a660429422
generated_at: '2026-11-16T15:51:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini 3 Pro Image demonstrated strong performance and leads on Elo
  score across all new
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 3ec001c1be78e2ca1a3e9c9646835e42c94d65f2dc647d21184e6680e273708a
---

# Gemini 3 Pro Image Model Card

This model card describes Gemini 3 Pro Image, a natively multimodal image generation and editing model built on Gemini 3 Pro. It accepts text and image input (up to 1M token context), outputs images (64K token output), was trained on TPUs with JAX and ML Pathways, and is evaluated mainly via human assessment on a new capability set (multi-character editing, chart editing, text editing, infographics, doodle editing, visual design) plus a regression set based on Gemini 2.5 Flash Image use cases, compared by Elo score against GPT-Image 1, Seedream v4 4k, and Flux Pro Kontext Max. The model leads on all new capabilities and the regression set, with multi-character editing at 1213±16, chart editing at 1209±18, and infographics at 1268±17. Known limitations include blurry small-font text rendering, imperfect character consistency, incomplete instruction following for mask/doodle editing, occasional spatial orientation confusion, and limited 3D reasoning and factuality; the knowledge cutoff is January 2025.

## Practical use

Useful for understanding the model's capability scope, Elo benchmark comparisons with competitors, known quality weaknesses (text rendering, character consistency, spatial orientation), and safety evaluations and mitigations (data filtering, SFT, RLHF, product-level filtering), supporting model selection and risk assessment.

## Evidence and limitations

The evaluation results are Google self-reported human-assessment Elo scores, i.e., company-reported data; training data details reference the Gemini 3 Pro model card rather than this report. The knowledge cutoff is January 2025, and the model card may be revised as the model is updated.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Image-Model-Card.pdf)
