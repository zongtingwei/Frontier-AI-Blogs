---
article_id: b81312713215b7fb66f5
source_content_hash: bbb8e23d922a516a6b4c6b0342e43ce683cedc4a93e11f4a83a365565c7935fc
source_summary_hash: eb4452fe06087b8a3201b9900927c34520fb4da1f7a9e24ea9d53a4de0525e48
generated_at: '2026-11-16T11:05:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Of its 2.2 million predictions, 380,000 are the most stable, making
  them promising candidates for experimental synthesis.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:39+00:00'
  input_hash: 182354b611755abae021ab2aa6a329c498b766312fe308e8dc9ac326623ee1cd
---

# GNoME Deep Learning Tool Discovers 2.2 Million New Crystal Materials

The blog describes GNoME (Graph Networks for Materials Exploration), presented in a Nature paper, which generates candidate crystals via a structural pipeline and a compositional pipeline, evaluated with Density Functional Theory (DFT) calculations and refined through active learning, yielding 2.2 million predicted new crystals, of which 380,000 are the most stable on the newly defined "final" convex hull. Officially reported figures include a materials stability prediction discovery rate raised from about 50% to 80% based on the MatBench Discovery benchmark, and 736 of the predicted structures independently synthesized by external labs.

## Practical use

Learn the method for AI-scale prediction of inorganic crystal stability (graph neural networks plus active learning with DFT validation); the 380,000 stable materials are being added to the Materials Project database and can inform materials research.

## Evidence and limitations

The 380,000 stable materials are computational predictions, with only 736 independently synthesized experimentally by external teams; the Berkeley Lab A-Lab autonomous synthesis of over 41 new materials is a collaborator-reported result, and real-world synthesis and application require further experimental validation.

[Source](https://deepmind.google/blog/millions-of-new-materials-discovered-with-deep-learning)
