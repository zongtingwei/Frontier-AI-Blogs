# Introducing mid-conversation instructions in the Gemini API

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-03

The Gemini API's Interactions API, in public preview, supports a system_input step sent mid-conversation that carries new rules at the same priority as top-level system instructions, plus per-turn tool updates via added_tools/removed_tools, without rewriting instructions or breaking prompt caching. Developers must keep the top-level system_instruction and tools list unchanged, insert system_input before a user_input, and conflicting later instructions take precedence. Each turn allows one system_input, and tool updates currently support only function tools, not MCP server tools.

## Practical use

Helps developers building long-conversation agents change permissions, rules, and available tools mid-session while reusing the cache to reduce cost and latency. Python code examples show concrete instruction injection and tool add/remove usage for session-level permission switching, operational state changes, and on-demand loading of large tool catalogs.

## Evidence and limitations

The feature is in public preview (v1beta endpoint, all Gemini 4 models), and Gemini Enterprise Agent Platform support was not yet available at the time. system_input and tool updates are only orchestration controls—the application backend must still authorize every function call, and untrusted external or end-user content should not be written into system_input.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates)
