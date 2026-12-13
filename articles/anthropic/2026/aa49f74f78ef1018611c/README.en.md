# Building multi-agent systems: When and how to use them

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-23

This official Anthropic resource article explains when multi-agent systems (multiple LLM instances with independent conversation contexts coordinated by code) outperform single agents. It identifies three applicable scenarios: context pollution, parallelizable subtasks, and specialization of tools or prompts, noting that multi-agent approaches typically consume 3-10x more tokens than single-agent ones. It covers splitting tasks by context boundaries (rather than by work type), five coordination patterns (generator-verifier, orchestrator-subagent, agent teams, message bus, shared state), and highlights the verifier-subagent pattern and its 'premature success declaration' failure risk.

## Practical use

Helps developers decide whether multi-agent architecture is worth adopting, offering migration signals (approaching context limits, managing 15-20+ tools, parallelizable tasks), checklists of good and bad split boundaries, and concrete verifier-subagent implementation code with prompt techniques to prevent shortcuts—directly usable for system design decisions and implementation.

## Evidence and limitations

Conclusions are based on production experience at Anthropic and deployed teams; token multipliers and tool-count thresholds are empirical guidance that may shift as model capabilities improve. Code samples are illustrative snippets needing refinement for production, and the efficiency figures are the authors' own observations or tests, not independent third-party evaluations.

[Source](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)
