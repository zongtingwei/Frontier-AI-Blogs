# GPT-Red: Unlocking Self-Improvement for Robustness

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-15

The article introduces GPT-Red, an internal automated red-teaming model that uses self-play reinforcement learning against a diverse set of defender models to generate prompt injection attacks, with attack samples fed into adversarial training for GPT-5.6. Officially reported results: it successfully attacked 84% of scenarios in a reproduced indirect prompt injection environment versus 13% for human red teams, and GPT-5.6 Sol's failure rate under its direct injection attacks dropped to 0.05%. The article also shows vending agent and Codex data exfiltration tests, emphasizing combining human red teams, layered defenses, and monitoring.

## Practical use

Provides a reference for building automated attack generation, adversarial training, and held-out scenario evaluation pipelines, and cautions that both task capability and over-refusal should be checked, so reduced normal operation is not mistaken for improved safety.

## Evidence and limitations

Data come from official evaluations; the human comparison, 0.05% failure rate, and real agent cases each have specific environments and statistical definitions, so they cannot be generalized as universal safety guarantees across deployments. GPT-Red was internal-only at the time.

[Source](https://openai.com/index/unlocking-self-improvement-gpt-red)
