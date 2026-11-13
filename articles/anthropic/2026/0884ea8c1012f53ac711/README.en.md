# Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-13

Anthropic integrated a governed semantic layer, analytics skills, and an evaluation system into Slack, using Claude Tag to answer ad-hoc data questions with business context drawn from internal docs and incident records. Deployment priorities include continuously refreshing skills, adding analytics conventions, tightening service-account permissions, and logging answers individually. Because queries run under a shared service account, channel members can request any data that account can access, with no per-user row-level security. The team also reports internal examples of proactive answers, periodic monitoring, and dashboard fixes after human review.

## Practical use

Offers an actionable deployment reference: define data access boundaries first, then validate skill updates, query auditing, and quality alerts, and finally expand analytics capabilities based on real questions.

## Evidence and limitations

The cited ~95% accuracy comes from a previously published foundational setup and cannot be treated as a measured result of this Slack deployment. Answer coverage and fix cases come from internal observation, and user feedback is only a proxy for accuracy.

[Source](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)
