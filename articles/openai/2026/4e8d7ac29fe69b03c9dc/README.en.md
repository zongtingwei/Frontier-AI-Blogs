# How Meesho lets AI clear low-risk pull requests

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-15

Indian e-commerce platform Meesho describes mReview, an AI code review system built on GPT-6.1 Sol and the Codex SDK. Multiple agents check for functional bugs, security issues, and performance impacts; a separate agent traces call chains to verify evidence, so findings that cannot point to specific code are never posted, and another agent deduplicates findings and publishes only blockers and warnings. The post cites an example where mReview caught an automated test that gave all products the same price and could not fail (a catch blind spot), which engineers fixed before merging. The system also scores each pull request's risk, auto-approving only low-risk changes once all comments are resolved, while high-risk changes go to human review.

## Practical use

The post offers a concrete pipeline design for multi-agent code review: cast a wide net for suspected issues, require verifiable evidence, then deduplicate and tier findings, plus a metric approach that measures tool trustworthiness by developers' comment-resolution rate. It is directly useful for engineering teams building AI-assisted review workflows.

## Evidence and limitations

The content is an OpenAI-published customer case, with results self-reported by Meesho engineers; the blog gives no specific bug-capture or comment-resolution figures. It covers only the company's internal usage and does not demonstrate replicable results in other environments.

[Source](https://openai.com/business/customer-stories/meesho-code-review-codex)
