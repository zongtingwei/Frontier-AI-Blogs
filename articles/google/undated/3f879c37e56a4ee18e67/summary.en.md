---
article_id: 3f879c37e56a4ee18e67
source_content_hash: 95720ce44e6a2b3c7bbc3c013c746fcd3f4c89d938c7c2b39ecd2f4dc6b9111e
source_summary_hash: 30910db8d2158ff667fb5fba1dc8e26544665496d704b46265462005e461adba
generated_at: '2026-11-16T15:52:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini 3.1 Flash Image is a member of the Gemini series of models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 999e54cef5fee85b43718d0f39ddea5fb8120ab8a6f5b4c8e4a5777460a7c227
---

# Gemini 3.1 Flash Image Model Card

The model card describes Gemini 3.1 Flash Image, a natively multimodal model built on Gemini 3 Flash that accepts text, image, audio, and video input and outputs images and text, with a context window up to 1M tokens and 4K token output. Released in February 2026 and trained on Google TPUs with JAX and ML Pathways, it is distributed via the Gemini App, Gemini API, and Google AI Studio. Evaluation (human side-by-side Elo, expert one-sided rating, and AutoRater) shows text-to-image overall preference Elo of 1079.0±7.0 (Thinking + Text Search + Image Search), beating Gemini 2.5 Flash Image (942.0±6.0), Gemini 3 Pro Image (1021.0±5.0), and GPT-Image 1.5 (1047.0±5.0), with broad leads on editing benchmarks; known limitations include blurry small-font text, poor long-paragraph rendering, imperfect character consistency, partially failed doodle-edit instruction following, occasional spatial confusion, and limited world knowledge, 3D reasoning, and factuality (knowledge cutoff January 2025).

## Practical use

Gives developers the model's input/output specs, evaluation methods and score comparisons, known quality limitations, and safety mitigations for assessing fit for poster text rendering, infographic generation, multi-turn image editing, and other professional image applications, plus deployment channels and usage boundaries.

## Evidence and limitations

Scores come from Google's own human-preference and AutoRater evaluations with officially constructed prompt sets, so selection bias is possible; the frontier safety conclusion is inferred from Gemini 3.1 Pro rather than direct CCL testing of this model; the January 2025 knowledge cutoff means the card may be revised as the model updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Flash-Image-Model-Card.pdf)
