---
article_id: 8b08da96a3bdafb35081
source_content_hash: 7f77c26c977ede0fb9c7ec13a7ad907f00568fd319f385aa0c7ac15aceb4fcb0
source_summary_hash: ddcd157f8c976ade920451553ce32cde9b56f763cdfbee88e7463689af62e263
generated_at: '2026-11-13T10:51:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the ability to decompose representations into independently understandable
  parts seems essential
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 51d642014a25e8a8d6781fef61d65c2c74521166836efdab69b1a70a122a7902
---

# Mechanistic Interpretability, Variables, and the Importance of Interpretable Bases

The essay draws an analogy between mechanistic interpretability and reverse engineering: parameters are like program instructions and activations like memory and variables, so understanding a computation requires understanding these representations first. The authors argue that decomposing high-dimensional activations into independently understandable features is key to sidestepping the curse of dimensionality, and that activation functions may encourage features to align with neuron basis directions, though polysemantic neurons complicate this decomposition. It closes with discussion of feature definitions, distributed representation, and modularity.

## Practical use

Helps build a conceptual framework for mechanistic interpretability, explaining why research focuses on features, neurons, and their connections rather than only local saliency or network modules.

## Evidence and limitations

This is an informal essay based on analogies and intuitions, not a general proof; feature definitions remain unclear, and no complete method for the polysemantic neuron problem is provided.

[Source](https://transformer-circuits.pub/2022/mech-interp-essay/index.html)
