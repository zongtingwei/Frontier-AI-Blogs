---
article_id: ab95a9724d1ed40d9332
source_content_hash: d8e8204ea481e32f236aeb8a46506e31866706cf5e5acaa92aacaf46649b1380
source_summary_hash: bcad7d7c3d1c9460c8ef87666eaa15ebd4473d466f7cc6699503ba68a28f7524
generated_at: '2026-12-09T01:07:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Nano Banana 3 is adapted from Gemini 3.6 Flash. For more information
  about the model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T01:08:27+00:00'
  input_hash: 6e989adf8f3890dd0877579447e5aa28ac535711b908f7dee84f4f6b04b1c0f6
---

# Nano Banana 3 Model Card

The report introduces Nano Banana 3, a native multimodal image generation and editing model in the Gemini 3 series, adapted from Gemini 3.6 Flash, with some extended capabilities depending on other Gemini models (e.g., Gemini 4 Hydrogen). Inputs support 64K tokens of text and images (total context window up to 1M tokens); outputs are images (4K tokens) and text (64K tokens). It is distributed via the Gemini app, Google AI Studio, Gemini API, Google Search, and Workspace. Evaluation used internal capability suites (text-to-image covering text rendering, factuality, font and color control; editing covering stylization, character consistency, ink edits, product recontextualization) plus regression sets, with SxS human evaluation (Elo) and one-sided AutoRater. Results as of December 2026: world knowledge 0.776, text rendering 0.716, transparency 0.93, Agentic Thinking 0.601, precise editing 0.824, Layer Decomposition Elo 1109±24; most metrics beat Nano Banana 2.1 and GPT-Image-2.5 Sunburst, but color control (1033 vs 1146) and stylization (1040 vs 1098) lag comparators or the predecessor. Known limitations include poor small-font text rendering, imperfect character consistency, instruction-following and ink-persistence issues in ink edits, rare retention of the input image subject's pose during edits, occasional left/right spatial confusion, limited world knowledge and 3D reasoning, and occasional slowness or timeouts. Human red-team evaluation showed content safety comparable to or better than Gemini 3 Flash; frontier safety assessments based on Gemini 3.1 Pro and 3.7 Flash judge it unlikely to reach T/CCL capability levels. Mitigations include synthetic captions, production filters, SynthID watermarking, and C2PA content credentials.

## Practical use

Useful for understanding the model's input/output specs, distribution channels, benchmark methodology and quantitative results, plus officially stated quality weaknesses (small-font rendering, character consistency, spatial localization) and safety assessment conclusions, aiding model selection and risk expectation management.

## Evidence and limitations

Results are December 2026 self-reported internal evaluations and Elo data, with some benchmarks being internal evals and no third-party verification; the frontier safety conclusion is inferred from evaluations of other Gemini models rather than measured directly. Knowledge cutoff is March 2026 (possibly January 2025 for some domains), and the model card may be revised as the model updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Nano-Banana-3-Model-Card.pdf)
