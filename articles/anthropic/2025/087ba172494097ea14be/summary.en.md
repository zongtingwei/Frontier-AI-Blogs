---
article_id: 087ba172494097ea14be
source_content_hash: 8cbd77aacf726661fffc77a13a8d7ffbfb436eefec30e88e9c0a880ee7a5e769
source_summary_hash: 0b858c6ff8e90c58d7c5114addd65d52f2c46136cdee731a386402db66af2de7
generated_at: '2026-11-13T10:53:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The only required file in a Desktop Extension is a manifest.json.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: 77c04f26b15989bd30e17ce000145838a6db14d57d491f2e787d4c2a7c49c86f
---

# Desktop Extensions: One-click MCP server installation for Claude Desktop

The article describes packaging local MCP servers, dependencies, and manifests as Desktop Extensions installed and configured through a GUI, reducing the burden of manually editing config files and handling environment dependencies. It covers bundled Node.js, system keychain storage for sensitive configuration, automatic updates, and enterprise management, with the specification and toolchain open; a page update notes the extension format was renamed from .dxt to .mcpb with backward compatibility.

## Practical use

Useful for MCP developers on distribution packaging, configuration declaration, and cross-platform adaptation, and for enterprises evaluating extension directories, pre-installation, and disable policies.

## Evidence and limitations

The specification is described as preview-stage, version 0.1, and the provided text lacks many command and configuration examples. Packaging and keychain protection do not by themselves prove extension code is safe or that business data will not be sent externally.

[Source](https://www.anthropic.com/research/desktop-extensions)
