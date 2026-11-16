# Learning more about Claude's mathematical capabilities

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-10

Anthropic's blog reports that an unreleased research version of Claude worked on the Riemann hypothesis and, without solving it, improved the lower bound on the fraction of zeta function zeros satisfying the hypothesis from 41.6% to 67.2%. The model did this in Claude Code across two sessions, roughly 31 million output tokens, and coordination of about 60 subagents, combining ideas from Aryan, Baluyot, and others and a 2000 Bombieri paper, with self-checks via numerical verification, mutual review, and arXiv novelty checks. Anthropic mathematicians Levent Alpöge and Ralph Furman verified the result, a Lean formalized proof produced with Eric Easley passed standard verification tools, and experts Brian Conrey and Dan Goldston also reviewed the paper.

## Practical use

Shows a concrete case of how an AI model combines existing analytic number theory results, the verification pipeline (human review plus Lean formalization), and a subagent-based workflow for mathematical exploration.

## Evidence and limitations

The result does not prove the Riemann hypothesis, and the blog does not claim the techniques could lead to a proof. Verification relied on Anthropic's internal mathematicians and a few experts, and the performance reflects a research-version model under specific conditions, not models generally or general mathematical ability.

[Source](https://www.anthropic.com/research/riemann-zeta)
