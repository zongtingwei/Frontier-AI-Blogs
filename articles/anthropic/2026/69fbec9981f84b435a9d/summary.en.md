---
article_id: 69fbec9981f84b435a9d
source_content_hash: f6994cd450f0543a329a8c9cc43ea53fb496709acec3065999767b68b70d5e5f
source_summary_hash: bd417f7ec568b79745776b549fe5e9ef23fb8145af1669cfde8e1a2ff13658a5
generated_at: '2026-12-01T04:38:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: uses about 70% less CPU per request and cuts median time to first token
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:39:34+00:00'
  input_hash: 874f387fbb675a6cea2341f156af72f578b28662f09cda42f943ee3209d5fca3
---

# Migrating our Messages API to Rust

Anthropic describes migrating its Messages API from Python to Rust, noting the core challenge was not code generation but verifying the new system behaved identically to production. With incomplete test suites, tests coupled to the Python implementation, and nondeterministic Claude output, the team used the production system itself as the verifier, via shadow runs, incremental checkpoints, and diff fingerprints, and organized inner (sandbox), outer (production traffic), and memory verification loops so Claude agents could automatically fix divergences. The company reports roughly 70% lower CPU per request and about 20% shorter median time to first token, with no downtime or feature-development freeze.

## Practical use

Offers a concrete engineering reference for migrating large online systems that tests cannot fully cover, showing how to design verification signals (shadow comparison, checkpoints, diff fingerprints) and multi-layer human-AI verification loops useful for teams planning major rewrites or agent-assisted production maintenance.

## Evidence and limitations

The figures are Anthropic's self-reported migration results for this specific high-traffic inference service, without independent audit. The approach relies on replaying a model call's output once and comparing diff shapes rather than content for privacy, so it may not fit deterministic services or contexts where traffic can be read; agent fixes still required human PR review and cannot be considered fully automated.

[Source](https://www.anthropic.com/research/migrating-api-to-rust)
