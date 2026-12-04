---
article_id: f120d71fbae9237ae23f
source_content_hash: ec856e613a0e0ad2d66eadaacd279e7f41a140b30c0bf8f09ad10ea699c47ce1
source_summary_hash: 5bc4678af9249c1c0f3135de00f8575204ae46f228dbb513a4edac0ff6ad5f2b
generated_at: '2026-12-04T12:16:32+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Run /claude-api managed-agents-secure in Claude Code to compare a
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:32+00:00'
  input_hash: c69e8c44c3567c10bb0f051158bd25348f40fe1696e5a1a7a62179f3d7cd0164
---

# Check Managed Agents security configuration with one command

The blog explains that running /claude-api managed-agents-secure in Claude Code compares a Claude Managed Agents agent's settings with Anthropic's published security guide. Before an agent enters production, administrators can perform this check with one command instead of manually comparing the guide line by line against their configuration.

## Practical use

This provides a quick pre-production check of an agent's configuration against the official security guide and reduces manual review steps.

## Evidence and limitations

The original only describes configuration comparison; it does not list the rules, output format, or coverage. The check is not equivalent to completing all security validation.

[Source](https://claude.com/changelog/managed-agents-security-check-in-claude-code)
