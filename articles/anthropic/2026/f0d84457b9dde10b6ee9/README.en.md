# Manage your organization from the ant CLI or any SDK

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-26

Claude's official changelog announced that the Admin API is now callable via the ant CLI or the Python, TypeScript, C#, Go, Java, PHP, and Ruby SDKs (client.beta.organization), eliminating the need to write raw requests or configure things manually in the Claude Console. Coverage includes organization info, members, invites, workspaces, API keys, rate limits, service accounts, workload identity federation, and customer-managed encryption keys.

## Practical use

Administrators can automate organization management programmatically using a familiar CLI or SDK instead of configuring each item by hand in the Console.

## Evidence and limitations

Usage and cost reporting, Claude Enterprise user management, and analytics endpoints still only supported curl at the time. The content reflects the changelog as of that date; current feature status should be checked against the latest documentation.

[Source](https://claude.com/changelog/admin-api-in-cli-and-sdks)
