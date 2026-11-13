# Running Codex safely at OpenAI

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-08

The article describes OpenAI's internal controls for deploying Codex: admin-enforced configuration, sandboxes, network policies, and command rules define the execution boundary, with approvals required for out-of-bounds actions. An automated review subagent weighs planned actions against recent context to decide whether to proceed, reducing human interruptions on routine tasks. OpenAI also logs prompts, tool executions, approvals, and network decisions for security alert triage and deployment tuning, with security staff reviewing the analyses.

## Practical use

Provides an architectural reference for enterprise deployment of coding agents, showing how to combine execution boundaries, user authorization, and interpretable audit records.

## Evidence and limitations

This is an account of OpenAI's internal practice, without attack interception rates, false-approval rates, or independent security validation; automated review and logging capabilities do not by themselves constitute a security guarantee.

[Source](https://openai.com/index/running-codex-safely)
