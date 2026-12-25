# Using a "chaos loop" to harden the Claude Docs launch: 60 server errors across billions of requests

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-17

About two weeks before the Claude Docs launch (Sept 4, 2026), Anthropic ran a persistent Claude Code session stress-testing a production-mirrored staging cluster with over a million synthetic docs per day while deliberately injecting failures (e.g., 10 million new docs in a day, 22,000 connections reconnecting simultaneously, servers killed, databases down). Claude read Datadog telemetry, proposed and deployed fixes, and re-ran tests in a loop for two weeks. The author chose Rust with minimal dependencies so every metric traced to their own code; Claude cut memory per large doc from ~3 GB to ~180 MB, reducing memory-optimized pods needed for launch from 500+ to ~50. After the Sept 16 launch, over 4.6 million docs were created by Sept 22, with only 60 server errors across 2 billion requests, and none of September's 629 production deployments were rolled back.

## Practical use

Provides concrete, reproducible steps for a single engineer: hook up telemetry MCP, have Claude write destructive load scripts at 10x real traffic, pick an easily measured stack, pre-write technical invariants, and pause for human approval on irreversible changes. Cost references: the author estimates a similar two-week effort for a small service at roughly $3,000–$10,000 (based on Claude Fable 5.2 API pricing, unvalidated by actual runs), and the full launch cost about $125,000 in inference.

## Evidence and limitations

The figures are self-reported, including server error counts, cost estimates, and the author's experiential comparison of internal research models with Claude Fable 5.2. The small-scale cost figure is a rough extrapolation rather than a measurement; Rust versus Go was not tested in a controlled comparison, the conclusions reflect only the author's own experience, and the cited 96% Vercel Turborepo speedup is a third-party self-reported result.

[Source](https://claude.dev/blog/chaos-loop-claude-docs-launch)
