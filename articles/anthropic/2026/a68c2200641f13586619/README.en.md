# The path to an AI-native SDLC: where and how to start

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-17

This article is an introductory expansion of the AI-native SDLC playbook, addressing how enterprises can begin the transition. Prerequisites include teams using Claude Code weekly in real work, agents able to read the codebase and ticketing system, session telemetry exported to existing monitoring, sandbox restrictions set up first (Anthropic's internal sandbox reduced permission prompts by 84%), one-click test and build runs, and a designated DRI plus executive sponsor. Execution then follows three steps: engineering, security, product, and release align on measurable overall speed and quality goals and classify risk into exploration/routine/critical tiers; use the last one to three months of data to identify the stage with the longest waits; then have one team fix that bottleneck on real changes, validating in shadow mode first before scaling against a baseline.

## Practical use

Provides engineers and managers with an actionable starting checklist: a six-item prerequisites checklist, wait-time measurement tables per stage (plan, design, build, test, deploy, maintain) with crawl/walk/run evolution tiers, and a four-quadrant decision chart based on speed and rollback rates after a 30-day pilot, usable for planning an organization's own AI-native SDLC pilot. The appendix gives concrete starting advice for legacy systems, large monorepos, and multi-repo setups.

## Evidence and limitations

Figures cited (e.g., doubled PRs, 40% lower rollback rate, 84% fewer sandbox prompts) come from Anthropic's internal experience or self-reported cases like Stripe and Intercom—company-reported results, not independent evaluations. Several features (e.g., Claude Approvals, PR Steward, Claude Security) are marked beta or as-of-then status, Claude Ship lacks Zero Data Retention, HIPAA configuration, and customer-managed keys, and the article explicitly does not promise solving all bottlenecks at once—fixing one reveals a new one.

[Source](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)
