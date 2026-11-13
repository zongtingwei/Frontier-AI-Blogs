# A shared playbook for trustworthy third party evaluations

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-29

The article argues that third-party evaluations should first distinguish capability elicitation, safety guardrail testing, and controlled comparisons, then choose harness, tooling, and budget accordingly, since these substantially change agent performance. Reports should disclose tasks, scoring, resource consumption, and validity checks, screening for reward hacking, refusals, data contamination, invalid items, and strategic underperformance. If added budget still raises scores, results should be interpreted as performance under a specific configuration or a capability lower bound, not a capability ceiling.

## Practical use

Offers a checklist framework for designing or reviewing agent evaluations, helping separate model differences from configuration differences and assessing whether safety conclusions match real attacker resource levels.

## Evidence and limitations

The article is OpenAI's methodological proposal, not an established unified standard; cited cases depend on their own tasks, budgets, and harnesses, and cannot be directly extrapolated to other models or deployed environments.

[Source](https://openai.com/index/trustworthy-third-party-evaluations-foundations)
