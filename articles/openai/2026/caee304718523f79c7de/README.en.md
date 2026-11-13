# How Perplexity Brought Voice Search to Millions Using the Realtime API

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-25

The article describes Perplexity's engineering experience using Realtime-1.5 for its voice product, covering long context, cross-platform audio, real-world noise, and tool calling. Instead of large updates, the team broke context into ~2,000-token chunks fed incrementally and used a Rust SDK to unify audio handling, reducing context loss and client differences. On interaction design, they used a voice lock to preserve the user's turn while limiting core tools to ten, with structured JSON separating spoken output from action markers.

## Practical use

Offers concrete troubleshooting directions for voice assistant development: context chunking and role semantics, unified audio pipelines, voice activity detection in noisy environments, and tool output formats.

## Evidence and limitations

This is a team's self-reported production practice without controlled comparisons or quantitative performance data; the authors acknowledge long context, multi-tool, and high-reasoning workloads still need improvement.

[Source](https://developers.openai.com/blog/realtime-perplexity-computer)
