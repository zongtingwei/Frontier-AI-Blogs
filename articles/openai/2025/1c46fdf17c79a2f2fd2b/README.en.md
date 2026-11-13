# gpt-oss-120b & gpt-oss-20b Model Card

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-05

The page introduces two open-weight, text-only reasoning models released under the Apache 2.0 license and a usage policy, supporting adjustable reasoning effort, tool use, structured outputs, and full chain-of-thought. OpenAI reports that the default gpt-oss-120b did not reach High indicator thresholds across three tracked capability categories, and adversarial fine-tuning tests for biology-chemistry and cyber domains also did not reach those levels. It stresses that once weights are open, access cannot be revoked or uniform safeguards added, so deployers bear responsibility for system-level safety design.

## Practical use

Helps distinguish a model's default safety behavior from deployers' safeguards and explains why open-weight risk assessment needs to include malicious fine-tuning scenarios.

## Evidence and limitations

The input is a model card overview without full experimental details; the primary safety testing targeted the 120b, and failure to reach thresholds in specific fine-tuning experiments does not prove all attack methods or downstream systems are safe.

[Source](https://openai.com/index/gpt-oss-model-card)
