# How to evaluate new models: four best practices from six teams

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-17

The post compiles evaluation practices from Optiver, Rogo, Deloitte, Walleye Capital, Factory, and Box: build evals from real work tasks, retest all effort settings when new models launch, score cost, latency, and consistency alongside pass rates, and keep updating the evals themselves. It cites concrete numbers, such as Optiver finding Opus 5.5 at medium effort matched Opus 5 at extra-high (75.7% vs 75.0%) while using 53% fewer output tokens, and Deloitte's code review evals showing Opus 5.5 at low effort catching 72% of known bugs versus 56% for Opus 5 at high effort.

## Practical use

Offers an actionable checklist for teams designing their own model evaluations: start from real work inputs and standards, sweep effort settings and reset defaults with new models, log latency, cost, and variance, and retire saturated tasks and add difficulty. The reported numbers can be used to compare quality-versus-token-cost tradeoffs across effort levels.

## Evidence and limitations

All figures are self-reported internal results from specific companies, limited to their workloads (finance, code review, business analysis, content management) and not necessarily generalizable. The numbers reflect model performance at publication time and are not predictions for future models; the post is an Anthropic resource and comparisons cover only its own models.

[Source](https://claude.com/resources/articles/how-teams-evaluate-new-models)
