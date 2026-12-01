# Migrating our Messages API to Rust

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-25

Anthropic describes migrating its Messages API from Python to Rust, noting the core challenge was not code generation but verifying the new system behaved identically to production. With incomplete test suites, tests coupled to the Python implementation, and nondeterministic Claude output, the team used the production system itself as the verifier, via shadow runs, incremental checkpoints, and diff fingerprints, and organized inner (sandbox), outer (production traffic), and memory verification loops so Claude agents could automatically fix divergences. The company reports roughly 70% lower CPU per request and about 20% shorter median time to first token, with no downtime or feature-development freeze.

## Practical use

Offers a concrete engineering reference for migrating large online systems that tests cannot fully cover, showing how to design verification signals (shadow comparison, checkpoints, diff fingerprints) and multi-layer human-AI verification loops useful for teams planning major rewrites or agent-assisted production maintenance.

## Evidence and limitations

The figures are Anthropic's self-reported migration results for this specific high-traffic inference service, without independent audit. The approach relies on replaying a model call's output once and comparing diff shapes rather than content for privacy, so it may not fit deterministic services or contexts where traffic can be read; agent fixes still required human PR review and cannot be considered fully automated.

[Source](https://www.anthropic.com/research/migrating-api-to-rust)
