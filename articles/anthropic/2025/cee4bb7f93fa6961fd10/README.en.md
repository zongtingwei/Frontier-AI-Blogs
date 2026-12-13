# Beyond permission prompts: making Claude Code more secure and autonomous

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-20

Anthropic's blog introduces two new sandbox-based features for Claude Code: a sandboxed bash tool (offered as a research preview and open-sourced) and Claude Code on the web, which runs in isolated cloud sandboxes. Sandboxing uses OS-level mechanisms (bubblewrap on Linux, seatbelt on macOS) to enforce filesystem and network isolation, allowing Claude to operate within preset boundaries without per-action permission confirmations. According to Anthropic's internal usage data, sandboxing reduces permission prompts by 84%, and Claude Code on the web uses a custom proxy for git interactions so sensitive data like git credentials never enters the sandbox.

## Practical use

Readers can enable the sandboxed bash tool via /sandbox to cut permission prompts and reduce prompt injection risk. Developers building their own agents can study the open-source sandbox-runtime for its dual filesystem/network isolation design and the credential isolation and scoped-credential proxy approach used in the cloud sandbox.

## Evidence and limitations

The 84% reduction in permission prompts comes from Anthropic's internal usage data, so it is a company-reported figure. The sandboxed bash tool was in beta research preview at the time, with details subject to official documentation, and sandboxing mitigates but does not eliminate prompt injection.

[Source](https://www.anthropic.com/research/claude-code-sandboxing)
