# Inference hooks can now check uploaded files

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-04

Claude.ai inference hooks can now inspect files uploaded in chats and classic Projects. For Enterprise organizations, endpoints can allow or deny a file based on its details, Microsoft sensitivity label, or content, before Claude stores it. File checking is a beta feature available only to Claude Enterprise, off by default, and enabled by an Owner in the Inference hooks section of organization settings.

## Practical use

Helps enterprise admins understand how to configure inbound review of uploaded files, blocking non-compliant files before storage; the setting is found at Organization settings > Data and privacy > Inference hooks.

## Evidence and limitations

The feature was in beta, available only on Claude Enterprise and disabled by default. The post is a changelog entry with no configuration details or test results; official docs are needed for specifics.

[Source](https://claude.com/changelog/inference-hooks-check-uploaded-files)
