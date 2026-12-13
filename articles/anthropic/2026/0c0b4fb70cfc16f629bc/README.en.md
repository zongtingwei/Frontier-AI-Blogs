# Claude Duet Safety, Privacy, and Security

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-23

The article describes the safety and privacy design of Claude Duet as a proactive agent: significant actions (sending sensitive messages, payments, deletions) require user approval, and sensitive information is handled in two tiers — 'never share' and 'share with consent'. Passwords, login tokens, and the browser are isolated from the model, with credentials passed via a separate machine the model cannot access; the browser runs in a dedicated virtual machine that returns only page text and screenshots. Testing includes eval tasks, red-teaming, external penetration testing, and a vulnerability bounty program.

## Practical use

Readers can learn the product's approval workflow, credential isolation architecture, and sensitive information handling, useful for evaluating adoption or borrowing agentic security design ideas; there is also a public bug bounty on HackerOne for reporting vulnerabilities.

## Evidence and limitations

The content is an official self-description of product mechanisms, with some features still being tuned (approval frequency, login methods, sensitive-information classifier accuracy), and the blog itself acknowledges checks can produce false negatives or positives. Security claims are design goals, not independently verified results.

[Source](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)
