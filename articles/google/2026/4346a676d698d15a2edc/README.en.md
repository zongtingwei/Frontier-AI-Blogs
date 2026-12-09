# Introducing mid-conversation instructions in the Gemini API

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-03

The Gemini Interactions API (preview) now supports a system_input step that can be sent mid-conversation to update system instructions at any time, plus dynamic addition and removal of function tools via added_tools and removed_tools, while preserving prompt caching from earlier turns. Previously, developers could only disguise instructions as user messages (lacking authority) or rewrite top-level instructions/tools, which invalidated cache and increased cost and latency. system_input takes effect at the same level as top-level system instructions and takes precedence over user messages, with the latest instruction winning on conflict; it is in public preview for all Gemini 4 models, with instruction tokens billed at standard input rates and no separate fee.

## Practical use

Developers can implement mid-conversation rule updates, permission switching, tool add/remove, and long-range instruction reinforcement in multi-turn agents. Example code shows the Python SDK usage, including inserting a system_input step before user_input and retrieving an audit trail.

## Evidence and limitations

The feature is in public preview and only supports function tool updates via the v1beta endpoint, not MCP server tools; only one system_input step per turn is allowed and it must precede user_input. The blog stresses it is only an orchestration control: the application backend must still authorize every function call, and untrusted user content should not be placed in system_input.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates)
