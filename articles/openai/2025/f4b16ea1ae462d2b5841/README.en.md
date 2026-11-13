# Trading Inference-Time Compute for Adversarial Robustness

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-01-22

The article reports preliminary experiments showing that giving o1-preview and o1-mini more inference-time compute reduced attack success rates across various math, factual question-answering, image, and safety tasks, sometimes approaching zero. The researchers also tested static and adaptive attacks and found the improvement is not universal: some attack success rates first rise then fall, others do not decline with more compute, and attackers can induce the model to stop or think ineffectively.

## Practical use

A research reference for treating inference budget as a variable in safety evaluation, suggesting attackers' resources, task capability, and actual compute usage should be examined together.

## Evidence and limitations

Findings are preliminary and do not cover all attack-dataset combinations; more compute is not a universal defense, with clear exceptions in settings like StrongREJECT and language-model-program attacks.

[Source](https://openai.com/index/trading-inference-time-compute-for-adversarial-robustness)
