# Suspend session deletion support ending and required migration

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-03

Administrators of Claude Desktop on a third-party cloud who used Suspend session deletion (sessionRetentionHold) had to act before 12 pm PT on December 17, 2026, or the idle sessions it preserved would be permanently deleted. Version 4.16336.0 and later ignore the setting and apply retention periods. Chats are deleted with their files, Cowork tasks with their uploads and outputs, and Code sessions with their conversations; uncommitted work in a chosen folder, projects, and memory remain.

## Practical use

To retain the sessions, first set chatSessionRetentionDays, coworkSessionRetentionDays, and codeSessionRetentionDays to 3,650 days in the configuration that sets them and in every per-group policy that sets any of them. After devices receive the new periods, remove sessionRetentionHold.

## Evidence and limitations

Deletion after the deadline is permanent, and users receive no warning in the app. All relevant configurations and per-group policies must be updated in the stated order before sessionRetentionHold is removed.

[Source](https://claude.com/changelog/suspend-session-deletion-ends-december-17)
