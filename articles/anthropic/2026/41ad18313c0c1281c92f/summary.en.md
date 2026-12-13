---
article_id: 41ad18313c0c1281c92f
source_content_hash: 42449674a972c4719f3ad259fa8ae7aeb89edb453e5c0718013d776ba748d6f4
source_summary_hash: 59be313666afbfd0dadaf4b679d4d25a099314594e50356fdff50dbb1348a221
generated_at: '2026-12-13T12:41:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: let you preview running apps, auto-review code, auto-fix and merge
  PRs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:05+00:00'
  input_hash: 5e74b400c7d0d598fb08493fe2adfce5c2d203222a99aa1377643838a50cfeeb
---

# Bringing automated preview, review, and merge to Claude Code on desktop

The Claude Code desktop app now lets users start dev servers and preview running apps in the interface, with Claude inspecting the UI, reading console logs, iteratively fixing errors, and accepting feedback on selected visual elements. A 'Review code' button auto-reviews local diffs with inline comments in the diff view, and for GitHub-hosted code it can monitor PR status via GitHub CLI, with auto-fix for CI failures and auto-merge after checks pass. Sessions can move between desktop, web, and mobile via /desktop or 'Continue with Claude Code on the web'.

## Practical use

Shows how developers can code, preview, review, monitor PRs, and merge in one interface, reducing switching between browser, terminal, and GitHub—useful for those evaluating or adopting the tool's workflow.

## Evidence and limitations

This is Anthropic's official product announcement, accurate as of publication; actual auto-fix and auto-merge effectiveness depends on CI configuration and the codebase, and no success rates or benchmark data are provided.

[Source](https://claude.com/resources/articles/preview-review-and-merge-with-claude-code)
