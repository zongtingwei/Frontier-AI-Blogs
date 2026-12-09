---
article_id: 24f20619219b831dda2f
source_content_hash: 72d5d2dec815962cc77a9b43962b80dcfd1a828ef20469c89882c11ac4b6496c
source_summary_hash: 501f6f7e52b335f18c2c34d3ae0817a9c2e557b1f002cbe417923ec84acbd519
generated_at: '2026-11-16T15:52:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a suite of highly-capable, natively multimodal reasoning models. Gemini
  3.1 Flash-Lite Image can comprehend
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 9d1dfba620e0a0aee3db978273ccf7221d13492245c01ee90daf7c94d4ac92a8
---

# Gemini 3.1 Flash-Lite Image Model Card

The report describes Gemini 3.1 Flash-Lite Image, a natively multimodal model based on Gemini 3.1 Flash-Lite that accepts text, image, audio, and video input (1M token context window) and outputs images (4K tokens) and text (64K tokens), trained on Google TPUs with JAX and ML Pathways. Evaluation used capability and regression sets covering text-to-image (general T2I, multilingual text rendering, visual design) and editing tasks (general editing, stylization, character/object editing, sketch editing, multi-image and multi-turn), with SxS human Elo/win-rate judgments and one-sided AutoRater scoring. Key results: Thinking-version Elo of 1059.0±7.0 on general T2I and 983.0±9.0 on general editing—below Gemini 3.1 Flash Image (Nano Banana 2, 1062.0±8.0 general editing) and GPT 2 Response API (1122.0±12.0), above Gemini 2.5 Flash Image. Known limitations include blurry small-font text rendering, imperfect character consistency, weak instruction-following in sketch editing, occasional spatial confusion, and a January 2025 knowledge cutoff; safety work included red teaming and independent trust assessment, with frontier safety evaluation by Gemini 3.1 Pro judging it unlikely to reach Critical Capability Levels.

## Practical use

Useful for understanding the model's official evaluation methodology and Elo levels on image generation and editing, and as a selection benchmark (compared in the same tables with Nano Banana 2, GPT 2 Response API, Flux 2 Pro, etc.). The known-limitations list helps users avoid weak areas like small-text rendering and character consistency before deployment.

## Evidence and limitations

Results are Google's self-reported SxS human Elo and AutoRater scores reflecting relative preference on specific eval sets, not real-world performance. Training data and architecture details refer to the Gemini 3.1 Flash-Lite model card and are not separately disclosed here; the frontier safety conclusion was extrapolated via Gemini 3.1 Pro evaluation rather than direct testing of this model.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Flash-Lite-Image-Model-Card.pdf)
