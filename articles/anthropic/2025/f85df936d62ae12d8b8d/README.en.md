# Beyond permission prompts: making Claude Code more secure and autonomous

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-08

The blog describes Claude Code's shift from per-action permission approvals toward sandboxing based on OS-level features, with two new capabilities. First, a sandboxed bash tool (research preview, partially open source) uses filesystem isolation to restrict accessible directories and network isolation to allow connections only to approved domains via a proxy, built on Linux bubblewrap and macOS seatbelt. Second, Claude Code on the web runs sessions in cloud-isolated sandboxes, where git credentials are validated through a custom proxy with scoped credentials so sensitive credentials never enter the sandbox. The blog notes that effective sandboxing requires both filesystem and network isolation; otherwise an injected agent could steal files or exfiltrate data.

## Practical use

Readers can learn to configure sandboxing in Claude Code via `claude --sandbox` to reduce permission prompts and defend against prompt-injection-driven file modification and data exfiltration, and can reference the open-source sandbox runtime when building their own agents to limit process access to directories and network domains.

## Evidence and limitations

The sandboxed bash tool was in research preview at the time, and some open-source links in the post were placeholders. Security depends on enabling filesystem and network isolation together and on users correctly configuring allowed paths and domains; the blog provides no quantitative security evaluation data.

[Source](https://claude.com/resources/articles/beyond-permission-prompts-making-claude-code-more-secure-and-autonomous)
