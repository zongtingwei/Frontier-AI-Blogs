# Teaching models to express their uncertainty in words

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-28

The blog describes how GPT-3 can generate an answer together with a confidence level in natural language (e.g. "90% confidence" or "high confidence"), without relying on model logits, and these verbalized confidences map to well-calibrated probabilities. According to the report, the model remains moderately calibrated under distribution shift and is sensitive to the uncertainty of its own answers rather than imitating human examples. The post also introduces the CalibratedMath task suite for testing calibration, comparing verbalized probabilities with uncertainty extracted from logits; both generalize their calibration under distribution shift.

## Practical use

Useful for understanding how to get language models to express calibrated confidence in natural language, and for the design of the CalibratedMath suite as a reference for evaluating uncertainty expression.

## Evidence and limitations

Results come from OpenAI's own experiments on GPT-3 at the time; calibration under distribution shift is only moderate, and claims that generalization relies on latent pretrained representations are evidence-based inferences, not causal proof.

[Source](https://openai.com/index/teaching-models-to-express-their-uncertainty-in-words)
