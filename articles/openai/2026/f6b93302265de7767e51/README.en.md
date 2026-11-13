# Harness engineering: leveraging Codex in an agent-first world

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-11

The article recounts a five-month internal product experiment in which Codex wrote all code and supporting engineering artifacts while humans defined goals, designed the environment, and verified results. The team reports a repository of about one million lines and roughly 1,500 merged pull requests, estimating it took about one-tenth the time of hand-writing. Key practices include a short AGENTS.md pointing agents to versioned knowledge bases, exposing interfaces and observability data to agents, and controlling code drift through architectural checks, tests, cross-review, and continuous cleanup.

## Practical use

Offers a concrete reference for building long-lived coding agent environments, especially for knowledge organization, machine-enforceable constraints, observability, and feedback-loop design.

## Evidence and limitations

The efficiency figure is a self-reported estimate from a single internal project, not a controlled comparison. End-to-end autonomy depends on purpose-built tooling and repository structure, and architectural consistency over years of maintenance remains unverified.

[Source](https://openai.com/index/harness-engineering)
