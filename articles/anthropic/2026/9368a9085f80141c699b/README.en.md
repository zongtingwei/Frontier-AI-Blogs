# Compliance API Transcripts for Microsoft 365 Sessions Become Generally Available

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-24

The Compliance API's local session endpoints became generally available for Claude for Microsoft 365 sessions in Excel, PowerPoint, Word, and Outlook, allowing retention and review systems to be built for them alongside Cowork and Claude Code. To look up a name from the ID on an activity, a Compliance Access Key with the `read:compliance_user_data` scope is required.

## Practical use

Compliance teams can include supported Microsoft 365 sessions in retention and review workflows and use a scoped access key to resolve activity IDs to user names.

## Evidence and limitations

General availability applies to local session endpoints for the listed Microsoft 365 application sessions. Name lookup requires the specified key and scope, and the post does not address other session types, fields, retention policies, or regional applicability.

[Source](https://claude.com/changelog/compliance-api-microsoft-365-out-of-beta)
