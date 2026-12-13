# Introducing Claude Duet

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-21

The blog introduces Claude Duet, an app that lets Claude run as a proactive agent: each morning it sends cross-app highlights, and it continuously runs delegated tasks in the background such as scheduling meetings, financial forecasting, and building dashboards, notifying users when work is done or needs review. Built on Claude Opus 5.5, it is available on iOS, Android, and claude.ai, and connects to over 6,000 connectors from Claude Marketplace (Gmail, Slack, QuickBooks, Gusto, Shopify, and more). Security measures include a trusted-agent framework, credential custody design, an automatic mode classifier, prompt-injection defenses, and a new dedicated classifier that blocks outbound transmission of the most strictly classified sensitive information.

## Practical use

Helps readers understand the app's functional boundaries and how it works: tasks run in the background in a virtual machine with its own browser, confirmation is required before important actions, and activities like securities trading and money transfers are prohibited. Useful for evaluating whether to use it to consolidate workflows such as daily email, invoicing, and recruiting, and for understanding its security design (inaccessible credentials, red-team testing, bug bounty program).

## Evidence and limitations

Claude plan usage limits apply, and background checks and large tasks consume quota differently. It may misread conversations or misjudge urgency, is weaker at personal tasks like booking travel, was unavailable at launch in the EEA, UK, and Switzerland, and Link virtual cards and Shop Pay purchases work only within the US. The small-business-owner testimonials are official anecdotes, not systematic evaluations.

[Source](https://claude.com/resources/articles/claude-duet)
