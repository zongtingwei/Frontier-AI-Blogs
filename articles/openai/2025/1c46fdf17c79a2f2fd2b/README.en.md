# gpt-oss-120b & gpt-oss-20b Model Card

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-05

OpenAI released gpt-oss-120b and gpt-oss-20b as open-weight, text-only reasoning models under the Apache 2.0 license. Both support tool use, full chain-of-thought, structured outputs, adjustable reasoning effort, and compatibility with the Responses API. According to the model card, capability evaluations and adversarial fine-tuning tests under the Preparedness Framework concluded that gpt-oss-120b did not reach the High threshold in the biology/chemistry, cybersecurity, or AI self-improvement categories.

## Practical use

Explains the architecture features of the two open models (customizability, CoT, structured outputs, reasoning-effort control), the official safety evaluation process and conclusions, and the special risks of open-weight models, including the note that deployers must add their own safeguards.

## Evidence and limitations

The safety conclusions are OpenAI's self-reported evaluation results, and SAG review is an internal process rather than independent third-party verification. The model card states that fine-tuning to bypass safeguards cannot be revoked or remedied by OpenAI, and users must implement system-level protections themselves.

[Source](https://openai.com/index/gpt-oss-model-card)
