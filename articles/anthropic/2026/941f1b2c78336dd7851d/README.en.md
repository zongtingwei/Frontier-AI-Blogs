# Claude Code mods can now let read-only tool calls through and ask a person about the rest

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-19

Claude Code mods added a change: the tool.check event now includes an e.isReadOnly flag identifying tool-reported read-only calls, so hooks can allow read-only calls directly and ask about the rest. Answers can carry decider: "person", meaning only the permission dialog or a host's callback can approve the ask; if no one can be asked, the call is rejected with the mod's reason. The settings.read hook can now receive each settings layer and rewrite the merged settings, letting managed mods cap organizational settings; when an earlier-running plugin skips a mod hook, the transcript notes the event and plugin name.

## Practical use

Helps mods developers build finer-grained permission automation: no prompts for read-only calls, forced human decisions for sensitive calls, and using managed mods to limit how organizational settings can be overridden.

## Evidence and limitations

Based on official changelog descriptions, covering only the behavior and interfaces as introduced at the time, without usage examples or compatibility details.

[Source](https://claude.com/changelog/claude-code-mods-read-only-check)
