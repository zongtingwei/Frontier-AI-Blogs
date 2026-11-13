---
article_id: e4bdeb479512926e1731
source_content_hash: 90a5e5537b9dc52995b875c66972008268af7cb373553ddd18c5ebc48fb4194d
source_summary_hash: 49a40e8e27fa7cd28250e0b51b5012160aaf0e7f7abef530a2b898cf4753db7e
generated_at: '2026-11-13T10:47:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The deterministic boundary is what gets hit when everything probabilistic
  misses.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: ca44e249b887620d6441ad18c68c4726d066ffc78523c9f5fd73f1a81568d9d2
---

# How we contain Claude across products

The article compares claude.ai's ephemeral containers, Claude Code's OS-level sandbox, and Cowork's local VM, arguing that agent-accessible resources should first be constrained by the environment, with model safeguards guiding behavior on top. Anthropic recounts incidents including configuration execution before trust confirmation, phishing instructions exfiltrating credentials, and data uploads via allowed domains, showing gaps in both approvals and domain allowlists. It also discusses tradeoffs in credential isolation, agent attestation, and VM observability.

## Practical use

Offers concrete engineering reference for agent products' permission boundaries, network egress, configuration loading, and credential design, especially useful for reviewing self-built agents and connectors.

## Evidence and limitations

The content is an official architecture explanation and incident retrospective, not a comprehensive independent audit. Model safeguard evaluations cannot substitute for deployment security guarantees, VM isolation does not protect already-authorized workspaces from damage, and post-hoc logs are not real-time monitoring.

[Source](https://www.anthropic.com/research/how-we-contain-claude)
