# Qodo builds context into AI code review with Codex

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-02

Qodo's Codex marketplace plugin exposes codebase rules, organizational knowledge, and pull request history to Codex, so coding agents can retrieve rules before writing code, then receive an independent Qodo review in the same session. The stated goal is catching cross-repository P0 issues in customer environments spanning over 10,000 repositories across different Git providers and Kafka-connected services. The post also mentions the Qodo team using GPT-6 Astra's high-effort setting for development and knowledge work, and considering OpenAI's Decisions API to pre-filter applicable rules from roughly 200 before handing them to the language model for reasoning.

## Practical use

Shows how to integrate organization-level code rules and an independent review step into a coding agent workflow, and how pre-filtering rules with the Decisions API can reduce inference costs—useful reference for building automated code review pipelines.

## Evidence and limitations

Content relies mainly on self-reported accounts and vision from Qodo executives and staff; cross-repo P0 detection capability and efficiency gains are company-reported with no independent benchmarks, and concepts like the 'software factory' are described as plans, not shipped features.

[Source](https://openai.com/index/qodo-codex-plugin)
