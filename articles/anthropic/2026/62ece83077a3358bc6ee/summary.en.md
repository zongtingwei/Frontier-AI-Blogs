---
article_id: 62ece83077a3358bc6ee
source_content_hash: a9fdb14de5d168707d93d6eee61d338cf859e12d7343aab6cb35b8d0d5154b9a
source_summary_hash: 523ccd23b304d4d45ac52da9d3278351d09256f89137c982e6beaf7231f2ab8c
generated_at: '2026-12-04T12:20:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A `modelPicker` setting curates the list with an ordered, labeled set
  of models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:20:04+00:00'
  input_hash: feb9c5aea330b28b334985a7ac824028a94fdf3611422fa02dfab22289c660b1
---

# Claude Code update: organizations can customize the model list and show contracted prices

Claude Code adds a modelPicker admin setting that lets organizations control which models developers see under /model, adding or replacing built-in models, including Amazon Bedrock and Google Cloud model IDs. A modelPricing setting makes /cost, the status bar, and telemetry calculate costs at contracted prices rather than list prices. In organizations that disallow API keys, developers can log in directly with a Console account via /login.

## Practical use

Admins can use these settings to configure a model whitelist for enterprise environments, display cost statistics at actual contract prices, and simplify login for teams without API keys.

## Evidence and limitations

This is an official changelog product update note describing newly added admin settings and login options; it includes no data evaluating how the features perform in practice.

[Source](https://claude.com/changelog/claude-code-model-picker-setting)
