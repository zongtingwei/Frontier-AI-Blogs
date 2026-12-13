# Claude Tag now supports personal connectors in channels

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-24

Claude Tag now supports personal connectors: when requests are made in Slack channels, Claude can use tools connected to the user's own account (such as personal calendar, Drive, or CRM) instead of only the shared connectors administrators attach to the channel. Users can review each response before posting, or use auto mode to post automatically (sensitive content still requires review), and Enterprise admins can require review for everyone. Activity is still attributed to the user's personal account, while the channel's own work continues through the channel service account.

## Practical use

The post clarifies the use cases and boundaries: it suits supervised collaboration (e.g., checking merged PRs against personal documents), while unattended tasks and channel-level operations still need shared connectors. It helps teams plan connector governance (proxy identity, personal-connector-only, or per-tool configuration).

## Evidence and limitations

It is a product announcement without evaluation data. Personal connectors do not support unattended runs; the feature launches first on the Team plan with Enterprise to follow, and availability should be confirmed in official documentation.

[Source](https://claude.com/resources/articles/claude-tag-now-supports-personal-connectors-in-channels)
