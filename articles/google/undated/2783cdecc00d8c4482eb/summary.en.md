---
article_id: 2783cdecc00d8c4482eb
source_content_hash: 0bface9f189a470128ad3dcc04038b8017618d702b813a5657ff462b2808f3ca
source_summary_hash: 7fd5a83468b8ec13e20ff05f20b5057720220cd8bea23672b6da517120b56f66
generated_at: '2026-11-16T15:52:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Nano Banana 2.1 is based on Gemini 3.6 Flash.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: fb0d3b4c0168266d0935e10393c4af1f156a77c3cc432dc7c0e9b9308d9905c9
---

# Nano Banana 2.1 Model Card: Gemini 3 Series Image Generation and Editing Model

The report introduces Nano Banana 2.1, an image generation and editing model in the Gemini 3 series built on Gemini 3.6 Flash. It supports text and image input (context window up to 1M tokens) and outputs images (4K tokens) and text (64K tokens), distributed via the Gemini App, Google AI Studio, the Gemini API, Google Search AI Mode, Google Ads, Google Flow, and Google Stitch. Evaluations cover text-to-image, editing (including character/product consistency, inpainting, and multi-image editing), and multi-turn conversations, using SxS human comparisons for Elo scores and one-sided AutoRater for factuality; October 2026 results show a Thinking-version overall preference Elo of 1050±14, generally higher editing benchmark scores than comparison models, and an infographic factuality score of 0.521. The report lists known limitations and states that human red-teaming and frontier safety evaluations found the model does not reach any Tracked or Critical Capability Levels (T/CCL).

## Practical use

Useful for understanding the model's architectural origin, input/output specs, distribution channels, benchmark methods and scores, and the officially listed limitations (text rendering, character consistency, spatial orientation) and knowledge cutoff (March 2026 for Gemini 3.6 Flash, January 2025 for some domains), aiding model selection and risk assessment.

## Evidence and limitations

The Elo scores and AutoRater factuality results are vendor-reported evaluations with confidence intervals but no third-party verification; training data, architecture, and safety details are deferred to other model cards such as Gemini 3.6 Flash and Gemini 3.1 Pro, and the frontier safety conclusion is inferred from related models rather than a direct assessment of Nano Banana 2.1. The report was released in October 2026 and reflects that point in time.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Nano-Banana-2-1-Model-Card.pdf)
