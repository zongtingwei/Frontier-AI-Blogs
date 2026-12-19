# Introducing gpt-realtime and Realtime API updates for production voice agents

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-28

The blog announces the general availability of the gpt-realtime speech-to-speech model and Realtime API updates, adding support for remote MCP servers, image input, and SIP phone access. OpenAI reports improvements over the December 2024 model on Big Bench Audio (82.8% vs 65.6%), MultiChallenge (30.5% vs 20.6%), and ComplexFuncBench (66.5% vs 49.7%), plus two new voices (Marin and Cedar) and pricing 20% lower than gpt-4o-realtime-preview ($32/1M audio input tokens, $64/1M output tokens, $0.40 cached input).

## Practical use

Readers learn about capability changes for production voice agents, evaluation figures, and integration options such as MCP, image input, SIP, and reusable prompts. For long sessions, token limits can be set and multi-turn conversations truncated to reduce cost.

## Evidence and limitations

The evaluation scores are OpenAI's internal results, with MultiChallenge and ComplexFuncBench converted from text tasks to audio versions by the vendor. The data is self-reported and not independently verified.

[Source](https://openai.com/index/introducing-gpt-realtime)
