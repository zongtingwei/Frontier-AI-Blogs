# 1Password increases engineering productivity 21% with Codex

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-08

1Password describes how it integrated Codex across the full software delivery lifecycle (planning, implementation, PR review, testing, security, and production triage). Its core-user engineering productivity rose about 20.9% and median PR cycle time fell 10.9%; debugging a defect spanning 10+ microservices dropped from roughly two hours to 5–20 minutes. On security, only secret references are kept in repositories and credentials are injected only when internal tools are called, preventing plaintext credentials from entering the model context.

## Practical use

Shows how Codex can be woven into each stage of a complete delivery pipeline, plus a zero-knowledge-style security practice for keeping plaintext credentials out of model context—useful reference for enterprises evaluating AI coding tool rollouts.

## Evidence and limitations

The 20.9% productivity gain, 553% ROI, and ~$784K annual capacity value are 1Password self-reported or modeled from assumptions (50 active developers, $250K annual cost each, 40% attribution, 75% realization rate), not independently audited; the causal degree of the speedups and productivity gains is unverified.

[Source](https://openai.com/index/1password)
