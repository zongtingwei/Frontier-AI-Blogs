# Agent Harness Design: 3 Patterns for Harnessing Claude's Intelligence

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-02

The blog presents three design patterns for building agents around Claude: rely on capabilities the model already has, simplify harness assumptions as the model improves, and set careful guardrails in the harness. Core practices include using tools Claude knows well (bash and text editors), letting the model orchestrate tool calls and filter outputs via code execution, progressively loading context with skills, using compaction and a memory folder for model-managed persistent memory, and controlling safety, cost, and UX through cache optimization and declarative tools. Evaluation data such as BrowseComp illustrate how autonomous orchestration and memory capabilities improve across model versions.

## Practical use

Gives developers a concrete trade-off framework for agent harness design: when to use generic tools, when to grant the model code execution and context management, when to promote actions into specialized tools with typed parameters, and specific principles for maximizing prompt cache hits (put static content first, avoid switching models mid-conversation, use tool search).

## Evidence and limitations

The evaluation figures are Anthropic's self-reported official results for specific model versions and settings (e.g., BrowseComp 45.3%→61.6%; Sonnet 4.5 at 43% with compaction vs. Opus 4.5/4.6 at 68%/84%), not guaranteed to reproduce elsewhere; Claude Code auto-mode was in research preview at writing time; and the Pokémon long-horizon task is a demo, not a rigorous benchmark.

[Source](https://claude.com/resources/articles/harnessing-claudes-intelligence)
