# /auto-mode-setup expands to multiple cloud platforms

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-19

The blog states that /auto-mode-setup then worked in sessions on Amazon Bedrock, Google Cloud, and Microsoft Foundry, behind the Claude apps gateway, and with telemetry disabled. This guided setup reads the project and its recent sessions, then drafts autoMode.environment entries telling the classifier which repositories, buckets, and domains are trusted. After the draft is accepted, Claude Code writes it to ~/.claude/settings.json.

## Practical use

This reduces manual environment-trust configuration and extends the auto mode setup workflow to additional cloud deployments and sessions with telemetry disabled.

## Evidence and limitations

The system generates a draft from the project and recent sessions, and the user must still accept it. The original does not report draft accuracy or the security-review outcome for these trust entries.

[Source](https://claude.com/changelog/auto-mode-setup-on-cloud-providers)
