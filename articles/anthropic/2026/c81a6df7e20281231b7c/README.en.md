# Long-running Claude for scientific computing

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-23

Using Opus 4.6 to develop a JAX cosmological Boltzmann solver, the article describes a multi-day scientific programming workflow: explicit goals, maintained progress and failure logs, testing against reference implementations, and coordination via Git and continuous execution loops. The author reports the project reached sub-percent agreement with the reference CLASS implementation across various outputs within days. Development still missed issues by testing only a single parameter point, and results did not meet requirements across all applicable ranges.

## Practical use

A workflow reference for rewriting, porting, and debugging numerical software with clear success criteria and reference implementations, emphasizing verifiable goals and retaining failure lessons across sessions.

## Evidence and limitations

This is a single development case with author-reported results, and the solver is not production-grade; the originally set full feature parity and 0.1% precision targets cannot be considered complete, and no general scientific-speedup figure can be inferred.

[Source](https://www.anthropic.com/research/long-running-claude)
