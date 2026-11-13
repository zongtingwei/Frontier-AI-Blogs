# Evaluating and mitigating the growing risk of LLM-discovered 0-days

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-05

Anthropic reports that Claude Opus 4.6, operating in virtual machines with standard tools and no task-specific frameworks, has found and validated more than 500 high-severity vulnerabilities in open-source projects. Through GhostScript, OpenSC, and CGIF case studies, the article shows how the model leverages commit history, dangerous-function patterns, and algorithmic reasoning to find and verify issues. The pipeline includes crash checking, deduplication, human verification, and patch development, plus internal activation probes and interventions targeting cyber misuse.

## Practical use

A reference for defensive pipelines combining code reasoning, traditional vulnerability tooling, and human review, particularly for understanding vulnerability trigger conditions beyond coverage metrics.

## Evidence and limitations

Results are vendor-reported and focus on more easily verifiable memory-corruption bugs. Vulnerability validation and patching involved human researchers, so it should not be read as fully automated, and no comprehensive discovery-rate or false-positive comparisons are provided.

[Source](https://www.anthropic.com/research/zero-days)
