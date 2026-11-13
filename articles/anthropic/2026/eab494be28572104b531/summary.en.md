---
article_id: eab494be28572104b531
source_content_hash: f7298cfba726ce57980bcec457053185d69b946770350599b8a9351daef64400
source_summary_hash: 3dc676be94ec816e7a76891a6b65d02f39ca5a72976ea2fec61904a2fa3f2b9c
generated_at: '2026-11-13T10:45:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We always leave merges to main and deploys to production up to people
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: 83b3ec3617440379b53d2e47fec6eac0f55e9830d27c54acd1c86ba6002a95cb
---

# How Block orchestrates Claude Fable across thousands of pull requests

In an interview, Block describes using Claude Fable 5 to plan large cross-repository code migrations and then directing smaller models to perform file modifications and tests, with progress observed through the Buzz collaboration workspace. The team evaluated efficiency across combinations of models and reasoning effort, while leaving merges to main and production deployments to humans, requiring two-person approval for deploys, and controlling risk with network allowlists, independent security checks, and model guardrails.

## Practical use

Provides a layered orchestration reference for large code migrations: assign high-level design and execution to different models, and incorporate cost choices, visibility, and release permissions into the system design.

## Evidence and limitations

The material is an interview with a company executive, with no controlled comparisons or complete metrics for scale and quality claims; refusing to bypass approvals in tests is not a general safety guarantee, and descriptions of on-demand customer product generation include future aspirations.

[Source](https://claude.com/resources/articles/how-block-orchestrates-claude-fable-across-thousands-of-pull-requests)
