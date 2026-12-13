---
article_id: 087ba172494097ea14be
source_content_hash: ce600211ef6e385fd71b853371f4b6d50f20af7960bc023b7b6f3811c19c80ff
source_summary_hash: 33d1d62733f60a46391a1be123fec44cb9db3dbc30198671bf8e2993879176f9
generated_at: '2026-12-13T12:42:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Desktop Extensions (`.mcpb` files) solve these problems by bundling
  an entire MCP server
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:19+00:00'
  input_hash: 7d48b0b22cd8111c7dc2c1a0fbe1351027ba4ebde8213e29d08b7696142bae6a
---

# Desktop Extensions: One-click MCP server installation for Claude Desktop

The blog introduces Desktop Extensions (.mcpb files), which package a local MCP server and its dependencies into a single installable file that users can install by double-clicking, with no developer tools, manual JSON editing, or dependency conflicts. A manifest.json declares capabilities and user configuration, sensitive data such as API keys are stored in the OS keychain, the Node.js runtime ships with Claude Desktop, and extensions support auto-updates. Anthropic open-sourced the MCPB specification and packaging tools, and offers a built-in extension directory, enterprise Group Policy/MDM management, extension blocking, and private directory deployment.

## Practical use

Developers can follow the blog's four-step process (create a manifest, declare user configuration, package, test locally) to wrap existing MCP servers as .mcpb files; enterprise admins can learn about pre-installation, blocking, and disabling the extension directory; users can understand the installation flow and key storage mechanism.

## Evidence and limitations

The specification was at version 0.1 at publication, and Anthropic explicitly noted the spec and macOS/Windows implementations may evolve. Features reflect the Claude Desktop preview at the time, including the .dxt-to-.mcpb renaming, so current support should be checked against official documentation.

[Source](https://www.anthropic.com/research/desktop-extensions)
