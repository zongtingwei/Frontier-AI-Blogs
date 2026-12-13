# A guide to the anatomy of effective commerce agents

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-02

The article describes Anthropic's hands-on experience building Claude-based commerce agents with retail, travel, and telecom teams. Architecturally, it recommends a single agent loop augmented with skills and tools instead of domain-split subagents to avoid state loss and added latency; tools should wrap existing enterprise systems and return only the fields the model needs, with UI components delivered via presentation tools. Performance relies on parallel tool calls, eager dispatch, prompt caching (example deployments achieved 90–99% cache hit rates), and tiered memory. For safety, the model may only stage changes, while monetary actions such as payments and price changes are enforced for approval by code-level harnesses.

## Practical use

Useful for engineers building consumer- or merchant-side agents: it offers decision rules for allocating content between system prompts and skills (based on traffic frequency), cache-prefix organization, snapshot-based evaluation methods, and CI evaluation gates for multi-team collaboration, plus an official reference implementation repo with retail and travel examples.

## Evidence and limitations

The content is based on Anthropic's deployments with enterprise customers and its internal evaluations (e.g., 13% higher recall from asynchronous memory extraction and 90–99% cache hit rates are all company-reported figures), not third-party controlled experiments. Results vary with traffic distribution, model versions, and business contexts, so specific numbers are not universally applicable.

[Source](https://claude.com/resources/articles/the-anatomy-of-effective-commerce-agents)
