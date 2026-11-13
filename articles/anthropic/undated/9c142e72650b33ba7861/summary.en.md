---
article_id: 9c142e72650b33ba7861
source_content_hash: b30e8b2cc102401b08aec4a6a45ebe1fc0f5d07b5d4ec170ceb4c38892db6427
source_summary_hash: 60fc60784d246701452f1933239ea216968cb7ed747eec961f01f220d735dfda
generated_at: '2026-11-13T10:51:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Features produced by sparse autoencoders (SAEs) offer an alternative
  to behavior-specific dataset curation.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 4f7c073684f289dbccc9a1367203af551808604e79f32a3548fe867bd6549709
---

# Circuits Updates - March 2024

A collection of preliminary interpretability research from Anthropic: in an 18-layer model, sparse autoencoder features from layer 9 were used to locate sport-category representations from a single athlete prompt, then trace attention heads extracting those attributes, generating hypotheses for circuit analysis. The team also revised earlier optimization guidance, noting that after other improvements and bug fixes, Ghost Grads, specific Adam parameters, and feature pruning no longer offered clear gains. The update also reviews Othello-GPT circuits, superposition computation, AtP* attribution patching, and post-ablation self-repair research.

## Practical use

Offers researchers an operational approach to starting circuit localization from SAE feature attribution, and a reminder to re-validate technique gains after optimization baselines change; discussion of gradient approximation miscalibration and post-ablation compensation helps cautious interpretation of component importance.

## Evidence and limitations

The authors explicitly frame the content as lab-notebook-style preliminary results rather than mature papers. The in-house circuit example is limited to a specific model and prompt, optimization conclusions depend on the training configuration of the time, and theoretical constructs, approximations, and observations from external work cannot be directly generalized to all models.

[Source](https://transformer-circuits.pub/2024/march-update/index.html)
