# Long-running Claude for scientific computing

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-23

Anthropic's Discovery team researcher Siddharth Mishra-Sharma used Claude Code in a multi-day autonomous agent workflow on an HPC cluster—CLAUDE.md plan files, CHANGELOG.md progress memory, a test oracle based on the CLASS reference implementation, Git coordination, and a Ralph loop to prevent premature stopping—to build clax, a JAX-differentiable cosmological Boltzmann solver. The task was outside the author's core expertise, and within days the agent achieved sub-percent agreement with the reference CLASS implementation across various outputs.

## Practical use

Offers a reusable template for long-running autonomous agent coding in academic labs, with concrete practices for progress files, test oracles, SLURM/tmux execution loops, and orchestration—directly useful for well-defined, quantifiable scientific computing tasks like numerical solver rewrites or legacy code migration.

## Evidence and limitations

Results are author-reported: the solver is not production-grade, does not reach acceptable agreement with CLASS across all parameter ranges, test coverage had notable gaps during development, and the agent made domain-novice mistakes. The sub-percent agreement is a single-project demonstration; generalization to other scientific tasks needs independent verification.

[Source](https://www.anthropic.com/research/long-running-claude)
