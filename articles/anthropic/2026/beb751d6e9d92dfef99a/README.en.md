# Claude Enterprise Analytics API Changes Session Counting

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

The blog reports that the Claude Enterprise Analytics API now counts a chat in Chat and Cowork unified as a session from the first time each UTC day that Claude successfully runs a Bash command or creates or edits a file in that chat, until the day ends. The old rule counted a chat after it entered a Cowork cloud sandbox where Claude runs code, including on later days. The gradual change can raise or lower session, message, user-activity chat, and other counts, and some spend for skills not made by Anthropic can be omitted.

## Practical use

This helps administrators interpret metric fluctuations around the rule change and use the release note to check each affected field rather than treating count changes as direct evidence of changed usage.

## Evidence and limitations

Existing chats may switch later than new ones and retain the old rule until they switch. Earlier activity is not recounted, the API does not identify which rule counted a chat, and some reported skill spend can be lower; the release note lists the affected fields.

[Source](https://claude.com/changelog/analytics-api-session-counting)
