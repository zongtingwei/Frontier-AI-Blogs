# Enterprise Admin Console Adds Claude Code and Microsoft 365 Add-ins

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

The blog reports that admins could enable organization sign-in for Claude Code and Claude for Microsoft 365 add-ins in the same console used for Claude Desktop, and manage their settings. After developers sign in through the terminal or VS Code, Claude Code applies the console settings as managed settings. While signed in, Remote Control, cloud sessions, voice mode, and connectors from their claude.ai account are unavailable. Organization sign-in is off by default, and console setup for these products is in beta for organizations that Anthropic has set up on the Enterprise Admin Console.

## Practical use

This supports planning unified sign-in and managed-settings deployment while addressing local developer configuration, member account choices, and data-routing implications in advance.

## Evidence and limitations

The console cannot require developers to sign in from Claude Code. If a computer already has any Claude Code managed setting, Claude Code ignores the console unless those settings name the organization. A local settings file can require sign-in but stops Claude Desktop on the same computer. Add-in settings apply only to members signed into the organization; members can change the connection or use another paid account, and with a personal plan, prompts and document content go to Anthropic. The add-in does not support Bedrock Mantle or custom Bedrock base URLs.

[Source](https://claude.com/changelog/enterprise-admin-console-adds-products)
