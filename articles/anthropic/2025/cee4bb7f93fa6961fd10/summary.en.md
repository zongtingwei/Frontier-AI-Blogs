---
article_id: cee4bb7f93fa6961fd10
source_content_hash: cf894035caf09ba14568e47da1b24592d2332b9c863342ea7bcf5c4d31fcbc62
source_summary_hash: 8ae29a2d4286546aa10eb8cbda0ff112e19fb6b846de9e98e58aeb42a9d924dd
generated_at: '2026-12-13T12:41:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: sandboxing safely reduces permission prompts by 84%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:17+00:00'
  input_hash: fae98ce03fdd801019f669d13dff4d94ca4b4492800084039aabf4e50ec56539
---

# Beyond permission prompts: making Claude Code more secure and autonomous

Anthropic's blog introduces two new sandbox-based features for Claude Code: a sandboxed bash tool (offered as a research preview and open-sourced) and Claude Code on the web, which runs in isolated cloud sandboxes. Sandboxing uses OS-level mechanisms (bubblewrap on Linux, seatbelt on macOS) to enforce filesystem and network isolation, allowing Claude to operate within preset boundaries without per-action permission confirmations. According to Anthropic's internal usage data, sandboxing reduces permission prompts by 84%, and Claude Code on the web uses a custom proxy for git interactions so sensitive data like git credentials never enters the sandbox.

## Practical use

Readers can enable the sandboxed bash tool via /sandbox to cut permission prompts and reduce prompt injection risk. Developers building their own agents can study the open-source sandbox-runtime for its dual filesystem/network isolation design and the credential isolation and scoped-credential proxy approach used in the cloud sandbox.

## Evidence and limitations

The 84% reduction in permission prompts comes from Anthropic's internal usage data, so it is a company-reported figure. The sandboxed bash tool was in beta research preview at the time, with details subject to official documentation, and sandboxing mitigates but does not eliminate prompt injection.

[Source](https://www.anthropic.com/research/claude-code-sandboxing)
