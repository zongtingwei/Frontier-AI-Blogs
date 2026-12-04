# Claude Managed Agents Add Automatic Tool-Call Permissions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-10

The post announced that the `auto` permission policy let Claude Managed Agents continue routine work and pause when the server could not decide. The server evaluated each agent or MCP tool call and ran it, denied it, or paused for approval, while tool-use events reported how each call was evaluated. Version 1.32.0 of the `ant` CLI added `ant beta:sessions connect` for following a session live, sending messages, and allowing or denying waiting tool calls; `--web` opened the Console session viewer served locally.

## Practical use

It reduces manual intervention for routine calls while preserving approval controls and live terminal intervention for uncertain cases.

## Evidence and limitations

The policy did not automatically approve every call, and the session-connection command was beta; no evaluation of permission-decision accuracy was reported.

[Source](https://claude.com/changelog/managed-agents-auto-permission-policy)
