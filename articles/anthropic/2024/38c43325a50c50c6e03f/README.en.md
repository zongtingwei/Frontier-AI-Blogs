# Building Effective Agents

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-12-19

Drawing on its experience building agents with customers, Anthropic distinguishes workflows with predefined code paths from agents where the model dynamically decides steps and tool use, and recommends starting with the simplest solution. It describes patterns such as prompt chaining, routing, parallelization, orchestrator-workers, and evaluator-optimizer loops, and emphasizes environmental feedback, clear tool interfaces, stop conditions, and human oversight. Autonomy should be added incrementally only when evaluations show that added complexity brings benefits.

## Practical use

Provides a practical framework for choosing an architecture based on task decomposability, openness, and evaluation criteria, plus advice on tool parameters, error prevention, and interface testing.

## Evidence and limitations

The recommendations come mainly from engineering experience and case studies, not controlled comparisons of the patterns. Autonomous agents can increase cost and compounding errors, and the page notes some tool ecosystem descriptions have since changed.

[Source](https://www.anthropic.com/research/building-effective-agents)
