---
article_id: 813d4035b2a5d4a3f556
source_content_hash: 9380eff29d3a55c783a5584de175ab2a93f546adb5dfea8778725056061280cb
source_summary_hash: 557d9f3c97546dc11ee24141c7635871b2432a6f388d160e7ee970b112ef8fbe
generated_at: '2026-11-13T10:51:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We treat PCA as a hypothesis-generation tool rather than a test
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:24+00:00'
  input_hash: 51349a5c449564eb451754a8bf104517e5b81b94331c014b5e83683ec6295c62
---

# HeadVis: An Interactive Tool for Investigating Attention Heads

HeadVis studies attention heads across datasets via attention patterns, outputs, statistical metrics, PCA projections, and QK/OV feature attribution. Case studies on Claude Haiku 3.5 reveal fuzzy induction, multiple behaviors within a single head, broader content-selection mechanisms, and attention suppression between related entities. The authors stress that narrow tasks can mask other head functions, and they open-source the frontend and backend API specs with demos for Haiku 3.5 and Gemma 3.

## Practical use

Provides a mechanistic interpretability workflow from metric filtering and sample browsing to feature attribution and controlled-input validation, plus concrete case studies for attention decomposition methods.

## Evidence and limitations

Some mechanisms receive only partial explanations, and PCA is used for hypothesis generation rather than proof; the 98% suppression result is limited to 185 constructed sentences. The open-source release lacks the full backend and some internal features, and superposition and high-rank feature interpretation remain unsolved.

[Source](https://transformer-circuits.pub/2026/headvis/index.html)
