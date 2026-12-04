# Compliance API Adds Transcripts for Sessions on Local Machines

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-11

The announcement says Enterprise organizations can use the beta Compliance API to include Cowork and Claude Code sessions on users' machines in audits, with some exceptions. An existing Compliance Access Key can list sessions across the organization, retrieve one session's metadata, or pull its transcript. Separately, Claude API responses carry an `anthropic-workspace-id` header identifying the workspace to which the request resolved.

## Practical use

This lets compliance teams incorporate local work sessions into audit processes and use the response header to verify the workspace associated with an API request.

## Evidence and limitations

The capability was in beta and limited to Enterprise. The announcement does not enumerate the exceptions or specify transcript completeness, latency, or retention rules, so coverage of every local session cannot be assumed.

[Source](https://claude.com/changelog/compliance-api-local-sessions-beta)
