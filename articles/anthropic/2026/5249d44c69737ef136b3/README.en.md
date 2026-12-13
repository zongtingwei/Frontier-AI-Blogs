# How Datadog built a “universal machine tool” for Claude Code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-21

Datadog uses AI coding tools company-wide, with Claude Code producing at least two-thirds of production code for targeted fixes, large refactors, component replacement, and building systems from scratch. As agents wrote more code than humans could review, Datadog went through three projects (Courier, BitsEvolve, Helix) before building Temper: agents write specifications instead of application code, and a deterministic kernel verifies them through four layers — symbolic reasoning, exhaustive state exploration, deterministic simulation with fault injection, and randomized property testing — so the verified artifact matches the running artifact. In the Helix dark factory, Temper serves as both the agent control plane, the tool-building layer, and the Helix control API.

## Practical use

Provides an architectural reference for teams wanting to build high-assurance software with AI agents: extract control logic into explicit hot-reloadable state machine data, keep compilation and verification outside the LLM, and distinguish between a generation bottleneck and a verification bottleneck.

## Evidence and limitations

The content is Datadog's engineering team's self-reported experience and official claims. Helix's productionization is still in progress, and its 2x–5x cost advantage comes from internal shadow-run observations without independent evaluation; Temper's universality is the authors' own view.

[Source](https://claude.com/resources/articles/how-datadog-built-a-universal-machine-tool-for-claude-code)
