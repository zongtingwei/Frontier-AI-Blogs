---
article_id: 41ad18313c0c1281c92f
source_content_hash: a69e2b8c9e6f7bfd796bc223d19559854e7bc92ae2bd081aa8545702913c92e2
source_summary_hash: 9c810bfb5adaa5240361352b25c94471432ce983cfa5a092b4229bd7f28fab80
generated_at: '2026-11-13T10:56:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Code on desktop can now start dev servers and preview your running
  app
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: fd97c7f343e27015e2c33d939e38634cd05443b20c3baca14a27b56f88455ad9
---

# Bringing automated preview, review, and merge to Claude Code on desktop

The article describes a set of updates to Claude Code on desktop: launching a dev server and previewing the running app, iterating using the UI alongside console logs, selecting visual elements to give feedback, and reviewing local diffs with inline comments. For GitHub pull requests, at the time of writing CI status could be tracked via GitHub CLI, with Claude attempting to fix failures or merging after checks pass, depending on user-enabled settings. Sessions can also move from the CLI to desktop, and from local desktop to the cloud.

## Practical use

Helps developers understand the integrated workflow from UI-based verification and local code review to PR tracking, plus how to continue sessions across devices.

## Evidence and limitations

Automated fixes and merging must be enabled by the user and are described as attempts; passing CI checks does not guarantee absence of defects, and the article provides no success-rate or efficiency comparison data for these features.

[Source](https://claude.com/resources/articles/preview-review-and-merge-with-claude-code)
