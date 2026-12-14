---
article_id: ac67a5f12ec971da5378
source_content_hash: aba3bf27c1954c0a80648d45b065f1525818f1fb608172b25cff758ad244a09e
source_summary_hash: 7fd1f119e8d3580bf82da3a79b46fa289a675a97e91db168a5fc8f85b132d635
generated_at: '2026-12-14T12:41:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Of these, 17 met our criteria. We’re releasing all 211 designs and
  their data as a resource for the field.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:16+00:00'
  input_hash: c0695fb4d7af3dcdb7e5730af8a1946cca3820e8e3029dd65aa57bfd638e7965
---

# How Claude designed protein binders against scorpion neurotoxins

Anthropic ran an internal research model largely autonomously for 64 hours in Claude Science, using 12 design tools to generate 318,484 protein designs and screening down to 180; after the team added 31, there were 211 total minibinder designs against five neurotoxins (Cn2, Ts1, AaH I, AaH II, LqhIII) from four scorpion species. Partners Adaptyv Bio and Twist Bioscience tested designs by surface plasmon resonance (SPR), and 17 met binder criteria, all against a single toxin. The strongest, Cn2-B1 and Cn2-B2, achieved single-digit nanomolar affinity for Cn2, and competition assays suggest they bind at or near the same site as the known neutralizing antibody LR.

## Practical use

It shows AI can design experimentally validated binders against multiple hard-to-target toxins in days; all 211 designs and experimental data are publicly released on Hugging Face for reuse in antivenom/antivenin research, and the article outlines a path from binding to drug development (venom-derived toxin verification, patch-clamp functional testing, mouse experiments).

## Evidence and limitations

Binding experiments used only lab-expressed recombinant toxins, with no neutralization verified in cells or live animals, so this does not constitute an antitoxin drug. Multi-toxin binders all failed to meet criteria, the single-toxin success rate (18%) matches prior protein design benchmarks, and external expert opinions were advisory rather than efficacy conclusions.

[Source](https://www.anthropic.com/research/claude-scorpion-toxin-binder-design)
