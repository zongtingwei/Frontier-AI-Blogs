---
article_id: fc4b373ad1f91614effa
source_content_hash: 302f7850124dd473c9b66a8146c7ad6498459aba139f212a7c4843669284c0bd
source_summary_hash: 48d9d5e0fbef8a2776166cad1564a02ed00adbddd72f882e0e50d535694ef666
generated_at: '2026-12-04T12:17:02+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: If your team approves each model before it's used
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:02+00:00'
  input_hash: 347e92b717aae2c7b9dcad7d1ee8a166dc21b8cb0fe500f42879f136ced612e0
---

# Claude Code Admins Can Block Specific Models

Admins could block specific models in Claude Code using the `deniedModels` managed setting, even when `availableModels` allowed them. For teams approving every model before use, setting `availableModelsMatch` to `exact` makes each `availableModels` entry permit only the version it names, leaving new releases blocked until explicitly listed.

## Practical use

The settings support model-by-model or version-by-version approval workflows in which new releases remain unavailable until reviewed and added to the allowlist.

## Evidence and limitations

The feature concerns administrator-managed settings in Claude Code. Exact matching requires maintaining an explicit version list, and the post does not describe other clients, wildcard behavior, or additional configuration conflicts.

[Source](https://claude.com/changelog/claude-code-denied-models)
