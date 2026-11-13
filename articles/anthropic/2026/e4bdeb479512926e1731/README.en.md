# How we contain Claude across products

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-25

The article compares claude.ai's ephemeral containers, Claude Code's OS-level sandbox, and Cowork's local VM, arguing that agent-accessible resources should first be constrained by the environment, with model safeguards guiding behavior on top. Anthropic recounts incidents including configuration execution before trust confirmation, phishing instructions exfiltrating credentials, and data uploads via allowed domains, showing gaps in both approvals and domain allowlists. It also discusses tradeoffs in credential isolation, agent attestation, and VM observability.

## Practical use

Offers concrete engineering reference for agent products' permission boundaries, network egress, configuration loading, and credential design, especially useful for reviewing self-built agents and connectors.

## Evidence and limitations

The content is an official architecture explanation and incident retrospective, not a comprehensive independent audit. Model safeguard evaluations cannot substitute for deployment security guarantees, VM isolation does not protect already-authorized workspaces from damage, and post-hoc logs are not real-time monitoring.

[Source](https://www.anthropic.com/research/how-we-contain-claude)
