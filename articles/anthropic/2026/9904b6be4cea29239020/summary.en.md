---
article_id: 9904b6be4cea29239020
source_content_hash: 840a6276fdf7bc93f24444432cff68af77023566b396f7c3cdb5187c8018e4fd
source_summary_hash: 2c866a43c04559297945ac8977f91e47e3f44d0f255de331a1eaf90bf5f9b3bc
generated_at: '2026-12-04T12:18:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: maps your repository, sends agents to look for vulnerabilities, and
  has separate agents verify each finding
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:19:49+00:00'
  input_hash: afe2eefae69f709ec7799b4243c7b36c3fa09c24b24609bd4f5ae26ba443bc26
---

# Claude Security now available in Claude Code (Beta)

Claude Security is now available as a plugin in Claude Code in beta, covering the terminal, VS Code extension, and desktop app. The plugin maps your repository, sends agents to look for vulnerabilities, and has separate agents verify each finding; it can also draft patch files for users to review and apply themselves. Users can scan an entire codebase or pre-commit changes, and each scan counts against usage.

## Practical use

Explains how to install claude-security via /plugin in Claude Code and run scans with /claude-security, useful for developers who want to check repositories or changes before committing.

## Evidence and limitations

The feature is in beta. The post provides no detection rates, false-positive rates, or evaluation data on specific vulnerability types; patches require user review, and scan results cannot replace security audits.

[Source](https://claude.com/changelog/claude-security-plugin-beta)
