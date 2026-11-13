# Rocket Money on building agents that fix their own code

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This interview covers Rowan, a Claude-based SMS financial assistant: requests are first routed by a classifier to single-responsibility subagents, then responses are consolidated. The team hardens repeated operations into scripts and has agents diagnose and repair flows that break when websites change, then hand execution back to code. Quality control combines structured outputs, deterministic evals, request scope limits, and classification of action results, with failures and critical decisions escalated to humans.

## Practical use

Provides an architecture reference for high-reliability consumer agents: combining explicit procedures with model judgment, improving fault isolation via responsibility splitting, and designing human handoff paths for failed operations.

## Evidence and limitations

The 100% accuracy figure is a team requirement, not a verified result; absence of noticeable hallucinations among test users is an interviewee report lacking sample size and independent evaluation. Gmail free-trial tracking and an in-app entry point were not yet launched at the time, and the extent of model progress is hypothetical.

[Source](https://claude.com/customers/rocket-money-qa)
