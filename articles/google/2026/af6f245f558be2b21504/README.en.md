# Varun Mohan interview: How agents in Google Antigravity are reshaping software engineering

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-30

Varun Mohan, head of Google Antigravity, introduces the Gemini 4 Neon, Hydrogen, and Carbon models, plus agent features such as Orchestrator, /swarm, and Remote Agents. Orchestrator dynamically switches between Carbon and Hydrogen within a single task; Google reports near-Carbon success rates on Terminal-Bench 4.0 while finishing tasks 19% faster and using 24% less quota. /swarm coordinates multiple agents in parallel across isolated workspaces with verification agents, and a Swarm UI provides a message board and trajectory graphs for real-time viewing and intervention.

## Practical use

Offers concrete design ideas for multi-model dynamic orchestration and parallel multi-agent workflows, plus engineering practices that make codebases easier for agents to verify: fast deterministic tests, clear compile and lint signals, reusable skills, and living documentation.

## Evidence and limitations

The efficiency and benchmark figures are Google's self-reported results, with no independently verifiable evaluation details provided; the discussion of how agents work reflects the author's personal views, and real-world effectiveness depends on each codebase's conditions.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan)
