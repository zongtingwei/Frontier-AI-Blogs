# Ollive AI keeps agents in check with the Decisions API and Codex

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-14

Ollive AI is building an insurance layer for AI accountability, using OpenAI's Decisions API to audit agent sessions line by line against industry rules, customer contract terms, and agent restrictions—for example, a healthcare customer-service demo where the agent read out a member ID without verifying the caller's identity. Developers can use Codex to locate violations, add identity checks, and validate the fix through three simulated calls. The team says an internal pilot showed the system scored 8% higher accuracy than customers' self-assessments, and Mohit Goyal says his coding work has shifted to Codex.

## Practical use

Shows how to use the Decisions API for rule-by-rule auditing of agent sessions and how to use Codex to pinpoint violations, fix them, and run simulated regression tests; readers can also reference its approach of logging agent behavior via Langfuse and Braintrust.

## Evidence and limitations

Accuracy and cost assessments are Ollive's own claims; the 8% accuracy improvement comes from a single-customer pilot comparison, and the healthcare scenario was a demo environment, with no wet-lab or clinical validation provided.

[Source](https://openai.com/business/customer-stories/ollive-ai-decisions-api)
