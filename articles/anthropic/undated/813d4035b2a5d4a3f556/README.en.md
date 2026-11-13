# HeadVis: An Interactive Tool for Investigating Attention Heads

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

HeadVis studies attention heads across datasets via attention patterns, outputs, statistical metrics, PCA projections, and QK/OV feature attribution. Case studies on Claude Haiku 3.5 reveal fuzzy induction, multiple behaviors within a single head, broader content-selection mechanisms, and attention suppression between related entities. The authors stress that narrow tasks can mask other head functions, and they open-source the frontend and backend API specs with demos for Haiku 3.5 and Gemma 3.

## Practical use

Provides a mechanistic interpretability workflow from metric filtering and sample browsing to feature attribution and controlled-input validation, plus concrete case studies for attention decomposition methods.

## Evidence and limitations

Some mechanisms receive only partial explanations, and PCA is used for hypothesis generation rather than proof; the 98% suppression result is limited to 185 constructed sentences. The open-source release lacks the full backend and some internal features, and superposition and high-rank feature interpretation remain unsolved.

[Source](https://transformer-circuits.pub/2026/headvis/index.html)
