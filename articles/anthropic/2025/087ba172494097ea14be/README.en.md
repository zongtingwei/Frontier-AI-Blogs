# Desktop Extensions: One-click MCP server installation for Claude Desktop

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-26

The article describes packaging local MCP servers, dependencies, and manifests as Desktop Extensions installed and configured through a GUI, reducing the burden of manually editing config files and handling environment dependencies. It covers bundled Node.js, system keychain storage for sensitive configuration, automatic updates, and enterprise management, with the specification and toolchain open; a page update notes the extension format was renamed from .dxt to .mcpb with backward compatibility.

## Practical use

Useful for MCP developers on distribution packaging, configuration declaration, and cross-platform adaptation, and for enterprises evaluating extension directories, pre-installation, and disable policies.

## Evidence and limitations

The specification is described as preview-stage, version 0.1, and the provided text lacks many command and configuration examples. Packaging and keychain protection do not by themselves prove extension code is safe or that business data will not be sent externally.

[Source](https://www.anthropic.com/research/desktop-extensions)
