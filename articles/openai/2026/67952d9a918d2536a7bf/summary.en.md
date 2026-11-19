---
article_id: 67952d9a918d2536a7bf
source_content_hash: aee139ba002dccce7a27d45f9ba36ebf3bf7270892996ce8f77336c2ae6293f1
source_summary_hash: e34803ae3abfa8adb2d9b2fe633bfddbb8a753f0938c2bd6c7005625422c0716
generated_at: '2026-11-19T03:46:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we built the Codex sandbox so Codex can work in your existing environment
  within filesystem and network limits
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:04+00:00'
  input_hash: f2fdf61b5e718df0b4f422191454f2899aa70bd1cfb295ecadaa7180e532a4f4
---

# Inside the Codex sandbox

OpenAI explains the sandbox for its Codex agent: instead of VMs or containers, it uses OS-level facilities—macOS Seatbelt, Linux bubblewrap with seccomp-bpf, and the Windows MXC library—to restrict command filesystem reads/writes and network access within the user's existing environment. Permissions are defined via configurable permission profiles, with a built-in :workspace profile allowing writes in the workspace, broad read-only access, and no network; enterprises can layer profiles and constrain choices with requirements.toml. Network restrictions are enforced by a shared network proxy applying per-domain rules, with unmatched requests forwarded to the user or to auto-review for approval.

## Practical use

Helps developers understand how Codex isolates command execution and its default permission trade-offs, so they can customize permission profiles, test configurations standalone with the codex sandbox command, or reuse the sandbox mechanism in their own tools (e.g., restricting MCP servers' write paths and network).

## Evidence and limitations

The sandbox is only one layer of defense-in-depth; the post notes malicious actions can still occur (e.g., injecting code into Git-ignored node_modules), some programs ignore proxy environment variables so wide wildcard rules can still allow DNS exfiltration, macOS Seatbelt is deprecated by Apple, and the Windows MXC migration is ongoing.

[Source](https://openai.com/index/inside-the-codex-sandbox)
