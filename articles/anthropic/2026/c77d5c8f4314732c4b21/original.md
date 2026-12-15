# Suspend session deletion ends December 17

Source: https://claude.com/changelog/suspend-session-deletion-ends-december-17

If you're an admin of Claude Desktop on a third-party cloud and use Suspend session deletion (`sessionRetentionHold`), act before 12 pm PT on December 17, 2026, or the idle sessions it kept are deleted for good. From then, [version 4.16336.0 and later](https://claude.com/docs/third-party/claude-desktop/changelog) ignore the setting, and your retention periods apply.

Chats are deleted with their files, Cowork tasks with their uploads and outputs, and Code sessions with their conversation. Uncommitted work in a chosen folder, projects, and memory stay. Users see no warning in the app.

To keep the sessions, update your configuration in this order:

1. Set `chatSessionRetentionDays`, `coworkSessionRetentionDays`, and `codeSessionRetentionDays` to 3,650 days in the configuration that sets them, and in each per-group policy that sets any of them.
2. Once devices have the new periods, remove `sessionRetentionHold`.
