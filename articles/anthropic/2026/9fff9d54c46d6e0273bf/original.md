# Unified Claude on by default on third-party clouds

Source: https://claude.com/changelog/unified-claude-desktop-on-by-default

Unified Claude is now generally available and on by default in current versions of Claude Desktop for organizations that use Amazon Bedrock, Google Cloud, or Microsoft Foundry. You type into one message box without first picking chat or Claude Cowork.

On a device that can run Cowork, the message starts a Cowork session that follows your Cowork settings, and on other devices it starts a chat. Earlier chats and Cowork tasks stay in the sidebar.

For admins, an unset `desktopHome` now reads as `standard`, which turns unified Claude on. If your configuration had chat on and Cowork off, your users now get Cowork too.

You can control unified Claude with the **Unified Claude** switch in the Enterprise Admin Console or with `desktopHome` through MDM or a bootstrap server. Setting `desktopHome` to `off` turns off both chat and Cowork and leaves Claude Code.

If you set `chatSessionRetentionDays`, set `coworkSessionRetentionDays` too.
