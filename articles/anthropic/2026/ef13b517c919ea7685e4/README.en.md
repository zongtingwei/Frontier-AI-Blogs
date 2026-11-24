# Using a "chaos loop" to harden the Claude Docs launch: 60 server errors across billions of requests

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-17

Anthropic describes how, in the three weeks before the Claude Docs launch, Claude Code sessions acted as coordinators (with up to 30 subagents) continuously running load-testing and fault-injection loops in a production-mirror staging environment: picking scenarios, running tests, reading Datadog telemetry, proposing fixes, deploying, and rerunning. Services were written in Rust with minimal dependencies to reduce signal noise from garbage collection so Claude could attribute failures accurately. After the September 16 launch, over 4.6 million documents were created in the first week, with only 60 server errors across 2 billion requests and no rollbacks; memory optimizations cut large-document usage from about 3GB to about 180MB and required pods from over 500 to about 50, at roughly $125,000 in inference costs, with the author estimating $3,000–$10,000 for a small team over a similar two-week iteration (not actually verified).

## Practical use

Shows how to build a Claude-driven long-running autonomous hardening loop: give Claude telemetry access, have it generate and execute load and chaos scripts in staging, gate irreversible changes like database schemas behind human approval, and state technical invariants. It also provides a five-step checklist and cost estimates for small teams to replicate the process, plus the prompting strategy of asking Claude for outcomes rather than individual tasks.

## Evidence and limitations

The data is Anthropic self-reported, based on a single internal project and an internal research model (the author says roughly equivalent to Claude Fable 5.2), with no controlled experiments. Cost figures are based on public list prices and the small-team estimate is speculative and untested; the choice of Rust over other languages was not compared, and the massive launch scale means infrastructure costs and practices may not generalize to ordinary projects.

[Source](https://claude.dev/blog/chaos-loop-claude-docs-launch)
