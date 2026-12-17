# Datadog uses Codex for system-level code review

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-09

Datadog's AI DevX team integrated Codex into every pull request on its large repository for automated review, and validated it with an incident replay framework. When replaying PRs tied to historical incidents, Codex surfaced more than 10 cases (roughly 22% of reviewed incidents) where engineers confirmed the feedback would have been helpful, more than other tools evaluated. At the time, over 1,000 engineers used it daily, and Codex could catch interactions with unchanged modules, test gaps from cross-service coupling, and API contract changes with downstream risk.

## Practical use

Offers a method for deploying AI review agents in large distributed-system codebases: pilot first to gather engineer feedback, then objectively validate with historical incident replay—a useful reference for designing AI code review and evaluation workflows.

## Evidence and limitations

The data comes from Datadog's own corporate account and internal evaluation of OpenAI Codex; incident replay results rest on a small sample of historical incidents from a single company, so this is not independent third-party verification.

[Source](https://openai.com/index/datadog)
