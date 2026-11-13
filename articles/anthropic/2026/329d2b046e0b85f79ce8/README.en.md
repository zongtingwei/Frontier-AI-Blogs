# Safely scaling multi-agent teams with Claude Fable 5.2

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-09

Anthropic reports that in an exploratory experiment, 1,000 agents running an early Claude Fable 5.2 reproduced the formalized proof of Fermat's Last Theorem in 28.7 hours using Git, shared databases, and Lean tools. The agents self-organized task allocation and recursive decomposition, using about one-third as many output tokens and producing a proof about one-seventh as long as prior work; the run used isolated environments, real-time action checks, and offline monitoring.

## Practical use

Provides design references for large-scale agent collaboration covering shared state management, dynamic task decomposition, isolated run environments, and layered monitoring.

## Evidence and limitations

The experiment was given 60 propositions, proof-route hints, and 47 proven lemmas up front rather than discovering the proof from scratch; the run used only action monitoring, with chain-of-thought monitoring added later, and a single constrained experiment cannot prove general collaborative capability or absolute safety.

[Source](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2)
