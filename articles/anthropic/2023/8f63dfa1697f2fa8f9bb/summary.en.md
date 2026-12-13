---
article_id: 8f63dfa1697f2fa8f9bb
source_content_hash: e1e010154b6af7b2d9ff32fbfe84dce106833efa0e319811a68cde03338cf420
source_summary_hash: 053d8fe19c58ea03a482285c7c876bc4e641c296cbd2e8f04da120631f3ef12f
generated_at: '2026-12-13T12:42:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In our tests, our CAI-model responded more appropriately to adversarial
  inputs while still producing helpful answers and not being evasive.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:08+00:00'
  input_hash: 25338b35b52b56c617d09a4d5777e1d83485a44688ac4e79e15a508519668b2a
---

# Claude's Constitution: Principles and Training Methods of Constitutional AI

The blog introduces Anthropic's Constitutional AI (CAI) method, which replaces large-scale human feedback with an explicit set of 'constitution' principles to guide model values. Training has two stages: the model first critiques and revises its own responses against the principles, then is refined with reinforcement learning using AI feedback based on those principles. Anthropic reports that CAI training improved both harmlessness and helpfulness over RLHF, that the model responded more appropriately to adversarial inputs without being evasive, and that harmlessness training relied entirely on AI supervision without human harmlessness data. The constitution's principles draw on the Universal Declaration of Human Rights, Apple's terms of service, DeepMind's Sparrow principles, non-Western perspectives, and Anthropic's own research; the blog lists all principles in full.

## Practical use

Readers can learn CAI's two-stage training pipeline, the concrete sources and design lessons for the principles (e.g., short principles generalize better, and principles can be added to curb preachy behavior), plus the complete principle list—useful for anyone studying AI value alignment, scalable oversight, and behavior-tuning methods.

## Evidence and limitations

The content reflects the methods and Claude version at publication, and Anthropic explicitly states the constitution is not final and will keep evolving; the performance claims are Anthropic's own reported tests, not independent evaluation. The constitution cannot solve all problems—boundary judgments remain contested, and principle selection reflects the designers' own trade-offs.

[Source](https://www.anthropic.com/news/claudes-constitution)
