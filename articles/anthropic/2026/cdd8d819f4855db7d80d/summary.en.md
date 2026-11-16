---
article_id: cdd8d819f4855db7d80d
source_content_hash: 77194a83019be22ff22c8603a4a8e87dde8b0a17f8588b1229bdeaa102fad621
source_summary_hash: 26e116bdbd743e8bbd15b15b170b32accde8782d59cc3c029b601980dab3f12b
generated_at: '2026-11-16T06:35:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We then developed updated training data for the classifier based on
  that constitution
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:37+00:00'
  input_hash: 333ec928f38fabd19b68c2b97cc5af98c0a6b6a131faf2eebb7259910b5aadd6
---

# Fable 5 updates its biosafety classifier to reduce model downgrades

Anthropic says it rewrote the rules for Fable 5's biosafety classifier, clarified the boundaries of harmless uses, and updated its training data using internal and external expert feedback before retraining it. The company reports that the update reduced model downgrades triggered by biology-related requests by about 85% in its cross-product tests, with fewer downgrades expected for everyday health, education, and some clinical tasks. At the time, requests deemed dual-use in areas such as virology, toxicology, and molecular design were still routed to Opus 5, while specialized biological research and drug development remained restricted.

## Practical use

The post helps users understand which scenarios are expected to see fewer downgrades and which requests remain restricted. It also offers a design reference for reducing safety-classifier false positives through more precise rules and retraining.

## Evidence and limitations

The roughly 85% reduction comes from company testing, and the supplied text does not detail the test methods, so it does not establish improved medical accuracy or clinical outcomes. The classifier still produces false positives, these scenarios are not guaranteed to avoid downgrades, and access pathways for trusted research remain a future development direction.

[Source](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)
