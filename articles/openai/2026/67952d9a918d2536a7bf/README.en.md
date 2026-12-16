# Inside the Codex sandbox

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-18

OpenAI's blog explains how the Codex sandbox is designed: rather than VMs or containers, it uses the OS's native sandboxing to restrict filesystem and network access of commands within the user's existing environment. Permissions are configured via permission profiles; the default :workspace profile allows writes within the workspace (.git etc. read-only), broad reads, and no network. macOS uses Seatbelt (SBPL), Linux uses bubblewrap with seccomp-bpf, Windows is migrating to Microsoft's MXC library; a shared network proxy filters requests by domain rules, and the `codex sandbox` command lets developers reuse the sandbox in their own tools.

## Practical use

Readers can learn how to define permission profiles in config.toml, configure network proxy domain rules and enterprise managed requirements, and use the `codex sandbox` command to test or wrap commands such as MCP servers to limit their file writes and network access.

## Evidence and limitations

The blog notes that Apple's Sandbox Profile Language is undocumented and sandbox-exec is deprecated, yet OpenAI plans to keep using Seatbelt; some Linux distributions disable user namespaces by default, which may affect bubblewrap. Deny globs are expanded only at startup so newly matching paths are not restricted at runtime, and the sandbox cannot stop all malicious behavior (e.g., injecting code into node_modules), requiring defense-in-depth with training and alignment.

[Source](https://openai.com/index/inside-the-codex-sandbox)
