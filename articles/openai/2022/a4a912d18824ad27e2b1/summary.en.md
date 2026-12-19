---
article_id: a4a912d18824ad27e2b1
source_content_hash: e494671df920cc41d85dbb61adf729ca17b968887ce30a433b62b99377316d32
source_summary_hash: 3fad9d2ead8c00cba7ea1b79e6b11c1a6eed04f7b6dffb1acd1810f431e45f94
generated_at: '2026-12-19T06:35:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the model generates both an answer and a level of confidence (e.g.
  "90% confidence" or "high confidence")
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:17+00:00'
  input_hash: 5f6e7afd87942ddd82ac0dcff52426f99ca7dd1430755638210e30595ffe8d48
---

# Teaching models to express their uncertainty in words

The blog describes how GPT-3 can generate an answer together with a confidence level in natural language (e.g. "90% confidence" or "high confidence"), without relying on model logits, and these verbalized confidences map to well-calibrated probabilities. According to the report, the model remains moderately calibrated under distribution shift and is sensitive to the uncertainty of its own answers rather than imitating human examples. The post also introduces the CalibratedMath task suite for testing calibration, comparing verbalized probabilities with uncertainty extracted from logits; both generalize their calibration under distribution shift.

## Practical use

Useful for understanding how to get language models to express calibrated confidence in natural language, and for the design of the CalibratedMath suite as a reference for evaluating uncertainty expression.

## Evidence and limitations

Results come from OpenAI's own experiments on GPT-3 at the time; calibration under distribution shift is only moderate, and claims that generalization relies on latent pretrained representations are evidence-based inferences, not causal proof.

[Source](https://openai.com/index/teaching-models-to-express-their-uncertainty-in-words)
