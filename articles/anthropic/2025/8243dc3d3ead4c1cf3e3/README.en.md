# Claude's extended thinking

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-24

The article explains extended thinking in Claude 3.7 Sonnet: the same model spends more reasoning steps and shows its thought process, though the visible content does not necessarily faithfully reflect its decision basis. Anthropic demonstrated capability changes via computer use, Pokemon, and science QA tests; with compute equivalent to 256 independent samples, a scoring model, and a maximum 64k thinking budget, GPQA reached 84.8%. It also discusses hiding thinking content, prompt injection defenses, and safety-level evaluations.

## Practical use

A reference for understanding the difference between serial and parallel reasoning compute, designing agentic capability tests, and using visible chain-of-thought cautiously for auditing.

## Evidence and limitations

The parallel compute method was not available in deployed models at the time, so high-compute evaluations do not represent default single-pass responses. The authors explicitly note the chain of thought is not faithful enough to rely on monitoring it alone for strong safety guarantees.

[Source](https://www.anthropic.com/news/visible-extended-thinking)
