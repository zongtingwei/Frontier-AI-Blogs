# Inside the Codex sandbox

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-18

OpenAI explains the sandbox for its Codex agent: instead of VMs or containers, it uses OS-level facilities—macOS Seatbelt, Linux bubblewrap with seccomp-bpf, and the Windows MXC library—to restrict command filesystem reads/writes and network access within the user's existing environment. Permissions are defined via configurable permission profiles, with a built-in :workspace profile allowing writes in the workspace, broad read-only access, and no network; enterprises can layer profiles and constrain choices with requirements.toml. Network restrictions are enforced by a shared network proxy applying per-domain rules, with unmatched requests forwarded to the user or to auto-review for approval.

## Practical use

Helps developers understand how Codex isolates command execution and its default permission trade-offs, so they can customize permission profiles, test configurations standalone with the codex sandbox command, or reuse the sandbox mechanism in their own tools (e.g., restricting MCP servers' write paths and network).

## Evidence and limitations

The sandbox is only one layer of defense-in-depth; the post notes malicious actions can still occur (e.g., injecting code into Git-ignored node_modules), some programs ignore proxy environment variables so wide wildcard rules can still allow DNS exfiltration, macOS Seatbelt is deprecated by Apple, and the Windows MXC migration is ongoing.

[Source](https://openai.com/index/inside-the-codex-sandbox)
