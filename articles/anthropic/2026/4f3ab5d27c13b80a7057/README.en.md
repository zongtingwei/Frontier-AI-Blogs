# Enterprise organizations could delete Claude Tag sessions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-04

Enterprise organizations could delete Claude Tag sessions and their transcripts. They could set Retention period for Claude Tag sessions under Organization settings > Data and privacy so that sessions inactive longer than that period were deleted. To delete one session started in Slack, an administrator could send a DELETE request with its ID to the beta Compliance API endpoint. Deletion stopped any work still running, discarded unsaved output, and could not be undone.

## Practical use

Enterprise administrators can use retention settings to limit inactive session and transcript storage, or the specified API to delete an individual Slack session after preserving any needed output.

## Evidence and limitations

The capability was stated for Enterprise organizations; individual deletion was described only for Slack-started sessions and required the beta Compliance API. Deletion is irreversible, interrupts running work, and loses unsaved output.

[Source](https://claude.com/changelog/delete-claude-tag-sessions)
