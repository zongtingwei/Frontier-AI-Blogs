# Claude Code's native downloads are smaller, and it uses less memory

Source: https://claude.com/changelog/claude-code-smaller-install

Claude Code's native install and auto-update downloads drop from about 340 MB to about 75 MB on Linux x64, because the native binary is zstd compressed. Code loads on demand instead of the whole bundle staying in memory, which saves roughly 40 to 70 MB per session.

Startup is faster too: sandbox and MCP setup no longer hold up the first frame.
