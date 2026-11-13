# Worse Together: How Performance Breaks Down in Multi-User Multi-Agent Teams

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-11

The research built four simulated environments with shared resources and compared a single coordinator against teams of agents each representing a different user, finding that group outcomes were worse for the agent teams in all four environments; three of the environments are released as MAMUBench. Failure modes included slow action, covering others' requests, and unfounded descriptions of other users' wishes. Mitigations were context-dependent: budget tasks benefited from an owner with explicit priorities, while joint ordering benefited more from forcing agents to read pending messages before submitting.

## Practical use

It informs the design of shared budgets, codebases, and order systems, and suggests evaluations should check overall benefit, user authorization, and message-processing order.

## Evidence and limitations

Results come from simulated users and constructed tasks and cannot be directly extended to all real teams. Group scores do not fully account for the cost of modifying others' work without consent, and some behavior judgments were made by models.

[Source](https://alignment.anthropic.com/2026/worse-together)
