# Office Hours: Building for the model that doesn't exist yet

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This is a transcript of Anthropic's Office Hours interview, in which Boris Cherny speaks with Ramp's CTO Rahul Sengottuvelu and Staff Software Engineer Austin Ray. Ramp describes its agent practices: the Inspect agent can connect to tools like GitHub, Linear, Slack, and Datadog to handle support tickets and fix issues, and more sessions are now triggered by automations than by humans; the blog covers their On-call Assistant, which has run on every incident since late February or March and produces root-cause analyses. Boris shares how dynamic workflows cut CI time from an 18-minute P50 to a 6-minute P50, and the group discusses the difference between loops and dynamic workflows, least-privilege guardrails, and the philosophy of building for models three to six months out rather than for current models.

## Practical use

Offers concrete reference points for enterprises adopting coding agents: declarative prompts, read-only service keys with multi-layer guardrails, analyzing single correct traces instead of aggregate benchmarks, no personal token budgets to encourage experimentation, and a decentralized agent-building culture.

## Evidence and limitations

The content is company-reported experience and interview conversation; efficiency gains such as the CI time reduction are self-reported and independently unverified. Test results for the Fable model reflect personal usage experience rather than formal evaluation, and Ramp's internal tools (Inspect, Glass, etc.) may not generalize.

[Source](https://claude.com/customers/ramp-boris-office-hours)
