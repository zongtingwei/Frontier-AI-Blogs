---
article_id: 27f90290421d1703d58b
source_content_hash: 8792dda6e044b6abdcf9a62751c5f3bc55d24520aac788d2ae775ccc9bc82301
source_summary_hash: 79a2378505820cd74f23e86d70d628a0a05751f72c5ee3c9ab6bc38e30bf74f6
generated_at: '2026-12-15T03:52:09+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: the router chooses Claude Haiku 5.5, Claude Sonnet 5.5, or Claude Opus
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:52:09+00:00'
  input_hash: 2d97b49fe41c01ca2bce0b49d8c37227b0aad28f1eb4a3679215606e64c71f4e
---

# Claude Enterprise Model Router Beta

The post announced that Claude Enterprise admins could enable a model router in organization model settings. With Auto selected, it chose among Claude Haiku 5.5, Claude Sonnet 5.5, and Claude Opus 5.5, plus an effort level, based on the first message of each new chat, while members could still switch models. Auto could become the default for the whole organization or selected custom roles and override related model and effort limits in the unified Claude experience.

## Practical use

Helps organization admins assess router configuration, default-permission effects, and cost variation under standard billing for whichever model Auto selects.

## Evidence and limitations

It was a beta and not every organization was eligible. Cost effects varied by organization, and the post provided no routing-accuracy or savings data.

[Source](https://claude.com/changelog/auto-model-router-beta)
