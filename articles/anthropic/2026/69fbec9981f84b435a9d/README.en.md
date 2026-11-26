# Migrating our Messages API to Rust

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-25

Anthropic's engineering blog describes migrating its Messages API—the main entry point for Claude and Claude Code clients—from Python to Rust. The core challenge was verification rather than generation: the Python version kept changing, model outputs were non-deterministic, and the team couldn't read user requests. They used shadowing (running the model once and replaying outputs to Rust), checkpoints to localize differing steps, fingerprints to group bugs, and three verification loops—inner (sandbox), outer (production traffic), and memory loops (accumulated rules and checks)—with Claude agents auto-fixing mismatches while engineers reviewed key points like PRs. Anthropic reports CPU per request down ~70%, median time to first token down ~20%, memory per request down over 80%, with no service disruption.

## Practical use

Offers a complete engineering playbook for using the old system as an oracle when rewriting production systems wholesale—shadow testing, checkpoints, fingerprint grouping, multi-level verification loops, and agent memory—applicable to large-scale code migrations and scenarios where verification becomes the bottleneck.

## Evidence and limitations

Results are Anthropic self-reported, based only on its Messages API traffic and code statistics from 2024–2026. The method assumes a request pipeline that can be compared step by step; applicability to non-replayable or non-streaming systems is unverified, and performance figures depend on specific workloads and deployment timing.

[Source](https://www.anthropic.com/research/migrating-api-to-rust)
