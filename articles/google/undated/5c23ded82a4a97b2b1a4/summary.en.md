---
article_id: 5c23ded82a4a97b2b1a4
source_content_hash: 9733c2cfa0e2665358034217264b9b849b8fd67a82a59260874f948e239b6297
source_summary_hash: f4ce7b034b257b265bdb3cf988caad6514e566c386d6a63eeecaf80679408f83
generated_at: '2026-11-16T15:51:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Veo 3.1 Lite T2V achieved 54.6% overall win-rate across 1000 prompts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: 5f776109844b9196ea0ecb27e5b6f455107fe59f7611fc755cfa08d11e62eeeb
---

# Veo 3.1 Lite Model Card

The report introduces Veo 3.1 Lite, a new addition to the Veo 3 series of video generation systems that synthesizes high-resolution videos with audio from text prompts or input images. It inherits its architecture, training data, data processing, and hardware/software details from the Veo 3 model card, and is distributed via API through Gemini API, Gemini AI Studio, Google Cloud / Vertex AI, Google Flow, and Google Workspace. In evaluations against Veo 3.1 Fast, it achieved a 54.6% overall win rate on text-to-video (T2V) across 1000 prompts and 47.2% on image-to-video (I2V) across 646 prompts; the report states safety evaluations found no safety regression relative to Veo 3.1, with intended use, limitations, and usage policies deferring to the Veo 3 model card.

## Practical use

Developers can quickly learn Veo 3.1 Lite's input/output forms, distribution channels, and win-rate comparisons against Veo 3.1 Fast to decide whether to adopt the API for high-resolution video generation with audio; architecture, data, and limitations require consulting the Veo 3 model card.

## Evidence and limitations

Architecture, training data, and known limitations are deferred to the Veo 3 model card without independent detail; evaluation results are only win rates versus Veo 3.1 Fast without methodology, raters, or dimensions, and are not absolute performance metrics; the safety conclusion is a developer-reported safety evaluation result.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-1-Lite-Model-Card.pdf)
