# GPT-Red: Unlocking Self-Improvement for Robustness

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-15

OpenAI trained an automated red-teaming model, GPT-Red, via self-play reinforcement learning alongside diverse defender models: the attacker is rewarded for eliciting valid failures (e.g., successful prompt injections), and the defender for repelling attacks while completing its original task. GPT-Red can break nearly every model it was pitted against, including internal and production models up to GPT-5.5; in a test reproducing the Dziemian et al. (2025) indirect prompt injection arena, it achieved an 84% attack success rate on GPT-5.1 versus 13% for human red-teamers. OpenAI reports that adversarial training with GPT-Red reduced failures on the hardest direct prompt injection benchmark by 6x compared to the best production model from four months earlier, with GPT-5.6 Sol showing only a 0.05% failure rate against GPT-Red's direct prompt injections and no impact on general capabilities.

## Practical use

Explains how to scale adversarial data generation via self-play reinforcement learning, integrate a red-team model directly into production model training, and design evaluations of attack transfer and efficiency using real cases (an Andon Labs vending machine agent and a Codex CLI agent across 10 data-exfiltration scenarios).

## Evidence and limitations

All results are OpenAI self-reported, based on internal environments, self-built benchmarks, and specific model versions (GPT-5.1 through GPT-5.6); fixes for the vending machine vulnerability were still being tested at the time. GPT-Red is used internally only and not deployed externally, its generalization is limited to the trained scenario types, and real-world effectiveness may change as new threats emerge.

[Source](https://openai.com/index/unlocking-self-improvement-gpt-red)
