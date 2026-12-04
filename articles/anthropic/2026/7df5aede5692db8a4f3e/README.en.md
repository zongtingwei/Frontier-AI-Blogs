# Files, Skills, and Enterprise user management APIs leave beta

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-19

The changelog presents the Files API, Skills API, and Enterprise user management as stable APIs. Requests to `/v1/files` and `/v1/skills` no longer require beta headers but remain compatible if sent, while Admin API group and custom-role endpoints no longer require `ce-user-management`; Files also gains page-based pagination and optional expiration, after which content cannot be retrieved through the API.

## Practical use

These changes support stable integrations for files, skills, and enterprise administration, with explicit file-retention controls.

## Evidence and limitations

The expiration description only states that content becomes unavailable through the API and does not specify other storage or deletion behavior.

[Source](https://claude.com/changelog/files-and-skills-apis-out-of-beta)
