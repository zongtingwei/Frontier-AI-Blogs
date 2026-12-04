# Unified Claude Enabled by Default on Third-Party Clouds

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-10

The changelog announced that Unified Claude was generally available and enabled by default in current Claude Desktop versions for organizations using Amazon Bedrock, Google Cloud, or Microsoft Foundry. Users typed into one message box without first choosing chat or Claude Cowork. On devices capable of running Cowork, a message started a Cowork session following the Cowork settings; on other devices, it started a chat. Earlier chats and Cowork tasks remained in the sidebar. For administrators, an unset desktopHome value was treated as standard, enabling Unified Claude, so users whose configuration had chat enabled and Cowork disabled also received Cowork.

## Practical use

Administrators could control the experience with the Unified Claude switch in the Enterprise Admin Console or with desktopHome through MDM or a bootstrap server. Setting desktopHome to off disabled both chat and Cowork while leaving Claude Code. Organizations setting chatSessionRetentionDays were advised to set coworkSessionRetentionDays as well.

## Evidence and limitations

The default behavior applied to current Desktop versions in organizations using the listed third-party clouds. Device support determined whether a session used Cowork or chat, and existing configurations could expose users to Cowork after the change.

[Source](https://claude.com/changelog/unified-claude-desktop-on-by-default)
