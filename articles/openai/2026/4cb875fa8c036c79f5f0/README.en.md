# Intuit and OpenAI build NightFalcon to secure complex workflows

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-03

Intuit and OpenAI jointly built NightFalcon, an AI security review system based on OpenAI models (provided via Daybreak Red and Daybreak Blue). The system first maps an application's services, data, and workflows using a code graph, then uses agents to investigate business logic flaws such as authorization gaps, excessive permissions, and missing authentication; high-severity findings are re-reviewed through adversarial review. Intuit reports 87% of findings were confirmed vulnerabilities that were fixed, most commonly authorization gaps (about 3 in 10) and excessive permissions (nearly 2 in 10); the system has been open-sourced.

## Practical use

Security teams can reference its workflow review approach: code graph mapping, agent investigation, adversarial evidence review, and report generation with reproduction steps. It is open-sourced, so its ideas can be reused or contributed to, and it suits pre-release and evolving cross-service business flow security review.

## Evidence and limitations

The 87% and other figures are Intuit self-reported data, not third-party evaluation. The report offers no baseline comparisons, false positive rates, or external deployment results, and effectiveness may depend on Intuit's own business context and configuration.

[Source](https://openai.com/business/customer-stories/intuit)
