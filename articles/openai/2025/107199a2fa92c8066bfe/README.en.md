# Intercom's three lessons for creating a sustainable AI advantage

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-30

Using its customer-service agent Fin as an example, Intercom distills its experience into experimenting with models early, building rigorous evaluation pipelines, and adopting a modular architecture that can be adjusted as models upgrade. The team combines offline tests on real support conversations with online A/B trials, checking instruction following, tool calling, resolution rate, and satisfaction; the company reports GPT-4.1 balanced reliability and low latency in its task evaluations, cutting cost by 20% versus GPT-4o. Choosing models per task also simplified some workflows originally planned around reasoning models.

## Practical use

Useful as a reference for a model-selection process spanning offline evaluation to online validation, and for decoupling model swaps from business architecture.

## Evidence and limitations

Cost and reliability results come from Intercom's own scenarios, without full data or independent verification. The article labels a completion metric as Pass@k while requiring all five runs to succeed, so readers should interpret it under that specific definition.

[Source](https://openai.com/index/intercom)
