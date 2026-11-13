# How Tolan builds voice-first AI with GPT-5.1

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-07

After integrating GPT-5.1 and the Responses API, Tolan cut voice startup time by more than 0.7 seconds and rebuilds context each turn from recent conversation, persona settings, retrieved memories, and tone signals. Its memory system combines vector retrieval with nightly compaction, removing redundant information and resolving contradictions to support topic changes and persona consistency. The team reports a 30% drop in memory recall misses based on in-product frustration signal statistics, and over 20% improvement in next-day retention after the new persona launch.

## Practical use

Offers a reference for context and memory engineering in low-latency voice products, showing how per-turn context rebuilding, fast retrieval, periodic compaction, and separate tone control combine.

## Evidence and limitations

The latency and retention improvements are team self-reported, with no controlled experiments or sample details disclosed. Memory misses used product signals as a proxy metric, retention changes cannot be attributed solely to the model upgrade, and no mental health outcomes are implied.

[Source](https://openai.com/index/tolan)
