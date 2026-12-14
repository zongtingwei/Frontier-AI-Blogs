---
article_id: 348440fa7e4c42e5775b
source_content_hash: de6b4e15c662589ff6f498014fbba6ad3157e6f244faf164f0bb365f27934996
source_summary_hash: 7ca3c25d413d061af3dfc276e4a50791e1c2008cc3ee595c04424dcd343c36b5
generated_at: '2026-12-14T12:41:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: ask Claude about recent commands you ran in the integrated terminal
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:23+00:00'
  input_hash: e1d69469b1db6331b7c33c385c760b866542b24a5e3490cbe8ec40f03c5f0ae9
---

# Ask about your VS Code terminal

In the VS Code extension, Claude can now read recent commands and their output from the integrated terminal, as well as files currently open in tabs, letting users ask things like "why did my build fail" in the chat panel without copying error messages. In Auto (default), Plan, or Bypass permission modes, Claude may query without asking; in Manual or Accept edits modes it asks first. Permission rules can require approval for every query, or access to terminal commands, open tabs, or both can be disabled.

## Practical use

Helps developers using the VS Code extension quickly understand the scope of this read capability, how behavior differs across permission modes, and how to control or disable terminal and tab access via permission rules.

## Evidence and limitations

Not available in some environments, including when using third-party providers or when telemetry is disabled. Behavior reflects the changelog as of the blog's publication date.

[Source](https://claude.com/changelog/vs-code-reads-terminal-and-tabs)
