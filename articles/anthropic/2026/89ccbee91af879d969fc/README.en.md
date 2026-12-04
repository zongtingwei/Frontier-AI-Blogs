# Claude Managed Agents adds multi-agent delegation and outcome grading

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-06

The blog says two features were in public beta under the managed-agents-2026-04-01 beta header. Multiagent orchestration lets a lead agent divide a job and assign pieces to specialists with their own models, prompts, and tools; specialists work in parallel on a shared filesystem, with per-agent activity traceable in the Claude Console. Outcomes uses a user-written success rubric, a separate grader in its own context window, requested changes, and another agent pass. Webhooks can also notify users when an outcome run is complete.

## Practical use

It supports workflows with parallel specialist delegation, auditable execution traces, and rubric-driven iteration.

## Evidence and limitations

These features were only in public beta at the time; the source provides no evaluations of quality, cost, speed, or grader reliability.

[Source](https://claude.com/changelog/managed-agents-multiagent-outcomes)
