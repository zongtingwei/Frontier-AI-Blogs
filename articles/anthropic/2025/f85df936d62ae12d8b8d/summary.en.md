---
article_id: f85df936d62ae12d8b8d
source_content_hash: 4d5d79966ec921f07a1500d092c79cb948db73a92e45d7c9b45765b6351eeb93
source_summary_hash: a663a708ce1cef0c0dc85d67f7ba9f3e96174256a6c0d4f92372e19238150e3e
generated_at: '2026-12-13T12:41:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Filesystem isolation, which ensures that Claude can only access or
  modify specific directories
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:47+00:00'
  input_hash: e2aa18db7fb84572a35afe04de4225a1b0ac87639dd39cebab3a4e158af0501a
---

# Beyond permission prompts: making Claude Code more secure and autonomous

The blog describes Claude Code's shift from per-action permission approvals toward sandboxing based on OS-level features, with two new capabilities. First, a sandboxed bash tool (research preview, partially open source) uses filesystem isolation to restrict accessible directories and network isolation to allow connections only to approved domains via a proxy, built on Linux bubblewrap and macOS seatbelt. Second, Claude Code on the web runs sessions in cloud-isolated sandboxes, where git credentials are validated through a custom proxy with scoped credentials so sensitive credentials never enter the sandbox. The blog notes that effective sandboxing requires both filesystem and network isolation; otherwise an injected agent could steal files or exfiltrate data.

## Practical use

Readers can learn to configure sandboxing in Claude Code via `claude --sandbox` to reduce permission prompts and defend against prompt-injection-driven file modification and data exfiltration, and can reference the open-source sandbox runtime when building their own agents to limit process access to directories and network domains.

## Evidence and limitations

The sandboxed bash tool was in research preview at the time, and some open-source links in the post were placeholders. Security depends on enabling filesystem and network isolation together and on users correctly configuring allowed paths and domains; the blog provides no quantitative security evaluation data.

[Source](https://claude.com/resources/articles/beyond-permission-prompts-making-claude-code-more-secure-and-autonomous)
