---
article_id: de99f7704bbf5e48b93f
source_content_hash: 2d51b434e3a46a7690eecb828340d2ca5b2799c070a41e65e961193fa2f1800f
source_summary_hash: a06d59c0d186f112d58a35ca9ff31da84fa98d768b0b81ec7ad7f4c3be41238f
generated_at: '2026-11-16T15:51:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: while Gemini 3.5 Flash excels at agents and coding, it does not have
  meaningful new capabilities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: a4076e04c1f5dfa6082ec05d8d555478f7d81f1f7b8ec23cd6e166d939194ed6
---

# Gemini 3.5 Flash Model Card

The report describes Gemini 3.5 Flash, a natively multimodal reasoning model in the Gemini 3 series built on Gemini 3 Flash, supporting text, image, audio and video input, a context window up to 1M tokens, 64K token text output, and thinking levels to trade off quality, cost and latency. Released in May 2026, it is distributed via the Gemini App, Gemini API, Google AI Studio, Google Search AI Mode and other channels; evaluations cover reasoning, coding, agentic tool use, multimodal, multilingual and long-context performance. Automated safety evaluations versus Gemini 3 Flash show: text safety -3.9%, multilingual safety -2.6%, image safety 0%, tone +8.9%, non-egregious refusals +0.8%; human review judged most safety score drops as false positives or non-serious. Human red-teaming (including child safety) met release thresholds with no serious findings; the Frontier Safety assessment concludes the model is unlikely to reach any Critical Capability Levels, with additional cyber testing remaining below CCL.

## Practical use

Useful for quickly learning the model's input/output specs at release (1M token context, 64K output), distribution channels, the specific automated safety score changes, and the Frontier Safety conclusions and their basis.

## Evidence and limitations

The card repeatedly defers architecture, training data, hardware, known limitations and safety policy details to the Gemini 3 Flash and Gemini 3.1 Pro model cards, which are not included here; specific benchmark scores are not listed. Safety evaluations are automated results the authors state are not directly comparable to prior model cards, and the Frontier Safety conclusion is extrapolated from Gemini 3.1 Pro evaluations.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-5-Flash-Model-Card.pdf)
