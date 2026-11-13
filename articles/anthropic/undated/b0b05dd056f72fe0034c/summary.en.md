---
article_id: b0b05dd056f72fe0034c
source_content_hash: c42b4e446550d72d39509d75a9c4996558be94bf7018629a94904872619c1ba0
source_summary_hash: 50e2efadc4d8cc3f7f50a2d92abada93faaf0c439989f47e4536322123f5463c
generated_at: '2026-11-13T10:51:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the sensitivity of one feature is not representative of how well the
  SAE captures
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 140d16baaf56cefe23dfa189c8a35dcd961b46841b3fe3411c547c13877a7c4a
---

# Circuits Updates - July 2024

This research update outlines five categories of obstacles to mechanistic interpretability: missing features, cross-layer superposition, attention superposition, interfering weights, and moving from local circuits toward holistic understanding; it also defines linear representation as additive composition and intensity scaling, discussing its constraints on multidimensional features. The article reports on reproducing a small Transformer circuits table and using Claude to screen conceptually related text to assess feature sensitivity, finding that single named features often miss relevant passages, suggesting concepts may be represented by multiple features jointly.

## Practical use

Useful for researchers choosing interpretability topics, checking circuit reproduction details, and distinguishing a feature's conceptual relevance from its coverage capability.

## Evidence and limitations

The authors explicitly frame the content as preliminary ideas and experiments; rare-feature 'dark matter' and several superposition mechanisms remain hypotheses. Circuit reproduction is limited to small models, and concept screening relies on model scoring with manual spot checks, so it cannot fully explain concept representation.

[Source](https://transformer-circuits.pub/2024/july-update/index.html)
