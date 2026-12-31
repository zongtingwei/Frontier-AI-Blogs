# How Tolan builds voice-first AI with GPT-5.1

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-07

Portola's voice AI app Tolan lets users have open-ended voice conversations with personalized animated characters. To handle the immediacy and topic shifts of voice chat, Tolan rebuilds its context window from scratch each turn, incorporating message summaries, character cards, vector-retrieved memories, and tone signals. Memories are embedded with text-embedding-3-large and stored in Turbopuffer for sub-50ms retrieval, with nightly compression of low-value memories and conflict resolution. The team reports that switching to GPT-5.1 cut voice response startup time by more than 0.7 seconds, reduced memory recall misses by 30% (measured via in-product frustration signals), and raised next-day retention by more than 20% after launching the GPT-5.1-driven character.

## Practical use

Shows concrete architecture patterns for voice-first agents: per-turn context rebuilding, vector-based memory retrieval, nightly memory compression, and dynamic personality/tone control—useful references for building low-latency voice AI with long-conversation consistency.

## Evidence and limitations

The efficiency and retention figures are team self-reported, and the recall improvement is based on in-product frustration signals rather than independent evaluation. Publication timing, ratings, and user scale reflect the blog at the time and may have changed since.

[Source](https://openai.com/index/tolan)
