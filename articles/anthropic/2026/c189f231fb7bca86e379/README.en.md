# Inference hooks enable security checks before prompts reach Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-05

The changelog describes pointing Claude at an organization's AI security server so governed prompts across claude.ai, Cowork, and Claude Code wait for the server's allow or deny verdict before reaching Claude, using the compliance team's existing policies. Requests are signed, failure handling is configurable, and every denial is recorded in the compliance Activity Feed.

## Practical use

It allows enterprises to apply existing data loss prevention and compliance policies across several Claude products, block prompts before inference, and retain denial records.

## Evidence and limitations

The feature was in beta only for Enterprise organizations and required the Owner or Primary Owner role to set up; no latency, accuracy, or availability measurements are provided.

[Source](https://claude.com/changelog/inference-hooks-beta)
