# Claude Opus 5.6 and data retention

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

The official announcement states that data retention policies are unchanged for Claude Free, Pro, Max, and Ultra plans and Claude Code. Enterprise customers using Opus 5.6 on the Claude Platform or related cloud platforms can enable Zero Data Retention (ZDR): customers encrypt and store data themselves, Anthropic's automated systems monitor for abuse, and neither Anthropic nor cloud provider personnel can access inputs or outputs. Self-serve platform customers' data is retained by default for 30 days by Anthropic or the cloud provider before deletion, with limited exceptions; companies without accounts can apply for ZDR via the Verification Portal.

## Practical use

Helps enterprise customers understand Opus 5.6 data storage options and compliance paths: they can confirm their plan's policy is unchanged, understand EFS's encryption and monitoring mechanisms, and learn the ZDR application channel and the 30-day default retention period.

## Evidence and limitations

EFS is recommended but not required for Opus 5.6; the 30-day retention has limited exceptions whose details require checking the linked support documentation. The announcement was updated December 22 and reflects the official wording at that time.

[Source](https://claude.com/changelog/claude-opus-5-6-data-retention)
