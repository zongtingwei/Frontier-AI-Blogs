# Reasoning models struggle to control their chains of thought, and that's good

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-05

OpenAI released open-source CoT-Control, using over 13,000 tasks to test whether models can alter their chain-of-thought format as instructed, such as avoiding keywords or using only lowercase letters. Evaluating 13 reasoning models, the authors found control success rates of 0.1% to 15.4% for the frontier models tested, with longer reasoning and more post-training generally associated with lower controllability. They conclude that actively rewriting chains of thought to evade monitoring was not yet a major risk at the time, and recommend continued tracking of this capability.

## Practical use

Provides a reusable proxy evaluation for chain-of-thought monitoring research, useful for tracking whether models become better at hiding or adjusting how their reasoning is expressed.

## Evidence and limitations

Following chain-of-thought formatting instructions is only a proxy for evasion capability; the study did not directly test models that naturally pursue misaligned goals. Low controllability alone does not guarantee monitorability, nor that future models will retain this trait.

[Source](https://openai.com/index/reasoning-models-chain-of-thought-controllability)
