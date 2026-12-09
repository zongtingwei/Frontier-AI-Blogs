---
article_id: 860b9e6fd6c347264e95
source_content_hash: 19aee851a8f22dcff63d73d2c916d55573d4664ed162d4e701f0afb5dd9d1955
source_summary_hash: 3de7dbb8fb6eac22ea505cca5bd592dc8e54c136b76b5ffcd627fd72db505402
generated_at: '2026-11-16T15:51:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Overall,

  Gemini 3.1 Flash-Lite outperforms Gemini 2.5 Flash-Lite across both safety and tone,
  while keeping

  unjustified refusals low.'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 67589163009782a377d932e14f1a14e1fdea88b05bb6e2cf69c045c597f47ed8
---

# Gemini 3.1 Flash-Lite Model Card

This model card introduces Gemini 3.1 Flash-Lite, a low-cost, fast, natively multimodal reasoning model in the Gemini 3 series built on Gemini 3 Pro, aimed at high-throughput, low-latency tasks such as translation and classification. It accepts text, image, audio, and video input with up to 1M-token context and 64K-token text output, is trained with Google TPUs, JAX, and ML Pathways (training data and architecture details refer to the Gemini 3 Pro model card), and is distributed via Google Cloud/Vertex AI, AI Studio, Gemini API, Gemini App, and Google Search AI Overviews. Evaluations (as of March 2026) cover speed, reasoning, multimodality, factuality, tool use, multilinguality, coding, and long context; internal automated safety evaluations versus Gemini 2.5 Flash-Lite show Text to Text Safety -1.18%, Multilingual Safety -1.84%, Image to Text Safety -21.7%, Tone +14.59%, and Unjustified-refusals -14.41%, with human review finding most declines to be false positives or non-serious; child safety red-teaming met release thresholds with no severe issues found, and frontier safety assessments—based on Gemini 3.1 Pro (Deep Think mode)—conclude the model is unlikely to reach any Critical Capability Levels (CCL).

## Practical use

Helps developers understand the model's positioning in the Gemini 3 series, its input/output specs (1M context / 64K output), distribution channels, use cases, and safety evaluation baselines; useful as a reference when selecting a lightweight model or writing compliance and safety assessment documents.

## Evidence and limitations

This is an official model card (updated May 2026); training data, architecture, and known limitations point to the Gemini 3 Pro model card rather than this document, and specific benchmark scores are not given in the text and require the official evaluation methods page. Safety results are automated evaluations rather than human assessment or red-teaming, use updated methodology not directly comparable to earlier model cards, and frontier safety conclusions are inferred from evaluations of Gemini 3.1 Pro.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Flash-Lite-Model-Card.pdf)
