# Long idle conversations get summarized in VS Code and the desktop app

Source: https://claude.com/changelog/idle-compaction-vs-code-and-desktop

Idle compaction also runs in the VS Code extension, and in Claude Desktop's Code tab for sessions on your machine or over SSH.

Leave a conversation of 200K tokens or more idle for about an hour and it gets summarized, so if the prompt cache has expired, your next message sends the summary instead of the whole conversation.

You'll see a notice that says `a summary written while you were away`. To turn it off, set `idleCompaction` to `false` in `settings.json`.
