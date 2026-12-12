# Auto-delete idle sessions in Claude Desktop on third-party (3P)

Source: https://claude.com/changelog/desktop-3p-session-retention

You can now have idle chat, Cowork, and Code sessions permanently deleted from people's devices automatically, along with the files the app stored for them, after a number of days you choose.

To start, set `chatSessionRetentionDays`, `coworkSessionRetentionDays`, or `codeSessionRetentionDays` to a number of days, one setting per kind of session; sessions are kept for any kind whose setting you leave unset.

Session retention is available now for organizations that run [Claude Desktop on third-party (3P)](https://claude.com/docs/third-party/claude-desktop/overview), which sends model inference through a provider the organization configures.

See the [docs](https://claude.com/docs/third-party/claude-desktop/data-storage) for more details.
