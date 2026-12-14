# How Claude designed protein binders against scorpion neurotoxins

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-20

Anthropic ran an internal research model largely autonomously for 64 hours in Claude Science, using 12 design tools to generate 318,484 protein designs and screening down to 180; after the team added 31, there were 211 total minibinder designs against five neurotoxins (Cn2, Ts1, AaH I, AaH II, LqhIII) from four scorpion species. Partners Adaptyv Bio and Twist Bioscience tested designs by surface plasmon resonance (SPR), and 17 met binder criteria, all against a single toxin. The strongest, Cn2-B1 and Cn2-B2, achieved single-digit nanomolar affinity for Cn2, and competition assays suggest they bind at or near the same site as the known neutralizing antibody LR.

## Practical use

It shows AI can design experimentally validated binders against multiple hard-to-target toxins in days; all 211 designs and experimental data are publicly released on Hugging Face for reuse in antivenom/antivenin research, and the article outlines a path from binding to drug development (venom-derived toxin verification, patch-clamp functional testing, mouse experiments).

## Evidence and limitations

Binding experiments used only lab-expressed recombinant toxins, with no neutralization verified in cells or live animals, so this does not constitute an antitoxin drug. Multi-toxin binders all failed to meet criteria, the single-toxin success rate (18%) matches prior protein design benchmarks, and external expert opinions were advisory rather than efficacy conclusions.

[Source](https://www.anthropic.com/research/claude-scorpion-toxin-binder-design)
