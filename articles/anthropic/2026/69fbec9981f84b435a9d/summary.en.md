---
article_id: 69fbec9981f84b435a9d
source_content_hash: 59d4f0944e7e0038381e40cef9c434a562057146abc0bff5665f18f214dedcbd
source_summary_hash: 3b11f087e3ef99bcb3aecd105443e41d47096cc579dba601835bce87ad4e2d7e
generated_at: '2026-11-26T01:31:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we turned the production Messages API itself into a verifier
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-26T01:32:34+00:00'
  input_hash: c3cccb99e59af0cc4b43c2126a71a39575a9f6fca90f2b220c44c919e731c44e
---

# Migrating our Messages API to Rust

Anthropic's engineering blog describes migrating its Messages API—the main entry point for Claude and Claude Code clients—from Python to Rust. The core challenge was verification rather than generation: the Python version kept changing, model outputs were non-deterministic, and the team couldn't read user requests. They used shadowing (running the model once and replaying outputs to Rust), checkpoints to localize differing steps, fingerprints to group bugs, and three verification loops—inner (sandbox), outer (production traffic), and memory loops (accumulated rules and checks)—with Claude agents auto-fixing mismatches while engineers reviewed key points like PRs. Anthropic reports CPU per request down ~70%, median time to first token down ~20%, memory per request down over 80%, with no service disruption.

## Practical use

Offers a complete engineering playbook for using the old system as an oracle when rewriting production systems wholesale—shadow testing, checkpoints, fingerprint grouping, multi-level verification loops, and agent memory—applicable to large-scale code migrations and scenarios where verification becomes the bottleneck.

## Evidence and limitations

Results are Anthropic self-reported, based only on its Messages API traffic and code statistics from 2024–2026. The method assumes a request pipeline that can be compared step by step; applicability to non-replayable or non-streaming systems is unverified, and performance figures depend on specific workloads and deployment timing.

[Source](https://www.anthropic.com/research/migrating-api-to-rust)
