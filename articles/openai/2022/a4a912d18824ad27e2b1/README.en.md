# Teaching models to express their uncertainty in words

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-28

The research reports that GPT-3 can generate answers together with natural-language confidence levels without reading the model's logits, with those confidences corresponding to reasonably well-calibrated probabilities. The authors propose the CalibratedMath task suite, compare language-expressed versus logit-derived uncertainty, find both retain some calibration under distribution shift, and present evidence that this generalization relates to latent representations linking answers to epistemic uncertainty in pretraining.

## Practical use

A research reference for designing QA systems that express confidence and for evaluating them, focused on checking whether stated confidence matches actual correctness rates.

## Evidence and limitations

The abstract claims only moderate calibration under distribution shift and cannot guarantee reliability on arbitrary tasks; the role of latent representations is an evidence-supported interpretation, not a full causal validation.

[Source](https://openai.com/index/teaching-models-to-express-their-uncertainty-in-words)
