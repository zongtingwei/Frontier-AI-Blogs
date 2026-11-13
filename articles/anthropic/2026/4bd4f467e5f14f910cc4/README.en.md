# Agent Harness Design: 3 Patterns for Harnessing Claude's Intelligence

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-02

The article proposes three harness design principles: use generic tools the model already knows, remove outdated orchestration as models improve, and keep necessary cost, interaction, and security boundaries. Examples such as filtering tool outputs via code execution, loading skills on demand, and compressing context with file-based memory illustrate letting the model manage more execution steps and information itself. Anthropic cites gains on evaluations like BrowseComp and describes practices including stable cached prefixes, dedicated structured tools, and continuously re-evaluating harness assumptions.

## Practical use

Gives developers concrete levers for auditing harness complexity: which tool outputs need not enter context, which instructions should load on demand, and which operations need independently audited boundaries.

## Evidence and limitations

The evaluations span different models, tasks, and configurations, so gains do not directly generalize to all applications. Simplifying orchestration does not mean removing safety boundaries, and auto-mode was still in research at the time.

[Source](https://claude.com/resources/articles/harnessing-claudes-intelligence)
