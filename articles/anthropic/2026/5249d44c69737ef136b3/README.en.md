# How Datadog built a “universal machine tool” for Claude Code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-21

Datadog's Temper has agents generate specifications that a deterministic kernel validates and executes, turning control logic into inspectable, reusable components. Each capability is described by behavior, data, and authorization contracts, and checked before loading via symbolic reasoning, exhaustive state exploration, deterministic simulation, and randomized property testing. The team applies it to Helix's agent management, dev tool integration, and control interfaces, aiming to address the verification and production coordination bottlenecks that emerge as code generation accelerates.

## Practical use

An architecture reference for agent infrastructure: explicitly define state machines and permissions, keep validation outside the model, and ensure the verified object matches the executed object.

## Evidence and limitations

It is a Datadog engineering case without independent verification or broad applicability testing. Helix was still moving toward production at the time, and cost advantages are observed potential, not realized benefits.

[Source](https://claude.com/resources/articles/how-datadog-built-a-universal-machine-tool-for-claude-code)
