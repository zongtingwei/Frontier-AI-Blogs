# Bringing automated preview, review, and merge to Claude Code on desktop

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-20

The article describes a set of updates to Claude Code on desktop: launching a dev server and previewing the running app, iterating using the UI alongside console logs, selecting visual elements to give feedback, and reviewing local diffs with inline comments. For GitHub pull requests, at the time of writing CI status could be tracked via GitHub CLI, with Claude attempting to fix failures or merging after checks pass, depending on user-enabled settings. Sessions can also move from the CLI to desktop, and from local desktop to the cloud.

## Practical use

Helps developers understand the integrated workflow from UI-based verification and local code review to PR tracking, plus how to continue sessions across devices.

## Evidence and limitations

Automated fixes and merging must be enabled by the user and are described as attempts; passing CI checks does not guarantee absence of defects, and the article provides no success-rate or efficiency comparison data for these features.

[Source](https://claude.com/resources/articles/preview-review-and-merge-with-claude-code)
