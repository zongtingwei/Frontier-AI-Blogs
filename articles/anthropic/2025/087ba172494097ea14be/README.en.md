# Desktop Extensions: One-click MCP server installation for Claude Desktop

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-26

The blog introduces Desktop Extensions (.mcpb files), which package a local MCP server and its dependencies into a single installable file that users can install by double-clicking, with no developer tools, manual JSON editing, or dependency conflicts. A manifest.json declares capabilities and user configuration, sensitive data such as API keys are stored in the OS keychain, the Node.js runtime ships with Claude Desktop, and extensions support auto-updates. Anthropic open-sourced the MCPB specification and packaging tools, and offers a built-in extension directory, enterprise Group Policy/MDM management, extension blocking, and private directory deployment.

## Practical use

Developers can follow the blog's four-step process (create a manifest, declare user configuration, package, test locally) to wrap existing MCP servers as .mcpb files; enterprise admins can learn about pre-installation, blocking, and disabling the extension directory; users can understand the installation flow and key storage mechanism.

## Evidence and limitations

The specification was at version 0.1 at publication, and Anthropic explicitly noted the spec and macOS/Windows implementations may evolve. Features reflect the Claude Desktop preview at the time, including the .dxt-to-.mcpb renaming, so current support should be checked against official documentation.

[Source](https://www.anthropic.com/research/desktop-extensions)
