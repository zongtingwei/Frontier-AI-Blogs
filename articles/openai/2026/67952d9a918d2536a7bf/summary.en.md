---
article_id: 67952d9a918d2536a7bf
source_content_hash: fc035ee9a822ce7c18e1e3220e06e4d1bf054ce0b637cb677b4d2e5c51915d3f
source_summary_hash: 02fdbaa5262b7ebb43659b6b54ab0592ba6107f0710304c2e8e827c6cd8fa839
generated_at: '2026-12-16T03:46:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we built the Codex sandbox so Codex can work in your existing environment
  within filesystem and network limits you control
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:17+00:00'
  input_hash: 4d014c5c19f94b2f521d026dbd664a23fc29c6f235e356bbfcc8f32ec8ce3ba8
---

# Inside the Codex sandbox

OpenAI's blog explains how the Codex sandbox is designed: rather than VMs or containers, it uses the OS's native sandboxing to restrict filesystem and network access of commands within the user's existing environment. Permissions are configured via permission profiles; the default :workspace profile allows writes within the workspace (.git etc. read-only), broad reads, and no network. macOS uses Seatbelt (SBPL), Linux uses bubblewrap with seccomp-bpf, Windows is migrating to Microsoft's MXC library; a shared network proxy filters requests by domain rules, and the `codex sandbox` command lets developers reuse the sandbox in their own tools.

## Practical use

Readers can learn how to define permission profiles in config.toml, configure network proxy domain rules and enterprise managed requirements, and use the `codex sandbox` command to test or wrap commands such as MCP servers to limit their file writes and network access.

## Evidence and limitations

The blog notes that Apple's Sandbox Profile Language is undocumented and sandbox-exec is deprecated, yet OpenAI plans to keep using Seatbelt; some Linux distributions disable user namespaces by default, which may affect bubblewrap. Deny globs are expanded only at startup so newly matching paths are not restricted at runtime, and the sandbox cannot stop all malicious behavior (e.g., injecting code into node_modules), requiring defense-in-depth with training and alignment.

[Source](https://openai.com/index/inside-the-codex-sandbox)
