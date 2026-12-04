# Claude Code Admins Can Block Specific Models

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-25

Admins could block specific models in Claude Code using the `deniedModels` managed setting, even when `availableModels` allowed them. For teams approving every model before use, setting `availableModelsMatch` to `exact` makes each `availableModels` entry permit only the version it names, leaving new releases blocked until explicitly listed.

## Practical use

The settings support model-by-model or version-by-version approval workflows in which new releases remain unavailable until reviewed and added to the allowlist.

## Evidence and limitations

The feature concerns administrator-managed settings in Claude Code. Exact matching requires maintaining an explicit version list, and the post does not describe other clients, wildcard behavior, or additional configuration conflicts.

[Source](https://claude.com/changelog/claude-code-denied-models)
