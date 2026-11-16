---
article_id: 0e2cd12268f543cc8b58
source_content_hash: a169a02bfea8de262432ef82d6e1dd9cb246492aa7d7186457c3959a37d4b310
source_summary_hash: 730a420622ae72c04fa6d1f073b49da65f0dbec073f378442fa1d614181996de
generated_at: '2026-11-16T15:52:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The knowledge cutoff date for Gemini 3.5 Flash-Lite is March 2026
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: e76eac19ba8eab8f3e6901df147c27cfa20d2d9d638389d878b4c628b394fa05
---

# Gemini 3.5 Flash-Lite Model Card

The model card introduces Gemini 3.5 Flash-Lite, a natively multimodal reasoning model in the Gemini 3 series built on Gemini 3.1 Flash-Lite, positioned for low cost and low latency in translation, classification, high-throughput tasks, and agentic workflows. It accepts text, image, audio, and video input with a context window up to 1M tokens and 64K output, was released in July 2026, and is distributed via the Gemini App, Google AI Studio, Gemini Enterprise Agent Platform, and Gemini API. The card reports internal automated safety evaluations versus Gemini 3.1 Flash-Lite (text safety 8.14% lower, multilingual safety 0.92% lower, image-to-text safety 0%, tone improved 3.04%, unnecessary refusals up 5.32%), human red-teaming by experts independent of the development team with child safety meeting release thresholds, and a Frontier Safety assessment inferring from Gemini 3.1 Pro results that the model is unlikely to reach any Critical Capability Levels; known limitations include hallucination, knowledge cutoff (March 2026 in some domains, January 2025 in others), occasional delays or timeouts, and ongoing jailbreak-resistance improvements.

## Practical use

Useful for checking the officially reported specifications, intended use cases (high-throughput document processing, video reasoning, coding, agentic workflows), safety evaluation data, and knowledge cutoff before selecting or deploying the model.

## Evidence and limitations

Architecture, training data, hardware/software, and detailed benchmark results are deferred to Gemini 3.1 Flash-Lite or external sites; safety results are automated evaluations, not human assessment, and the card notes new methods are not directly comparable to prior model card results. The Frontier Safety conclusion is an inference from Gemini 3.1 Pro rather than direct evaluation of this model, and content reflects the July 2026 release state, so product availability may have changed.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-5-Flash-Lite-Model-Card.pdf)
