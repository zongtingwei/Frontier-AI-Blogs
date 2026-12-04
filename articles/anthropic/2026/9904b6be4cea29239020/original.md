# Vulnerability scanning in Claude Code

Source: https://claude.com/changelog/claude-security-plugin-beta

Claude Security now runs in Claude Code as a plugin, in beta for all Claude Code users in the terminal, the VS Code extension, and the desktop app. You can check a whole codebase or only your changes before you commit, and the plugin works on any repository you can clone.

The plugin maps your repository, sends agents to look for vulnerabilities, and has separate agents verify each finding. It can also draft fixes as patch files that you review and apply yourself. Each scan counts toward your usage.

To start, install `claude-security` from the official Anthropic marketplace through `/plugin`, then run `/claude-security`.
