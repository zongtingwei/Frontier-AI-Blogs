# How Claude designed protein binders against scorpion neurotoxins

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-20

Anthropic ran an internal research model largely autonomously in Claude Science, with one initial prompt and four follow-ups over about 64 hours, to de novo design protein minibinders against five neurotoxins (Cn2, Ts1, AaH I, AaH II, LqhIII) from scorpion species in four regions. Using 12 design tools, Claude generated 318,484 designs and screened down to 180, with the team adding 31; Adaptyv Bio and Twist Bioscience tested all 211 by SPR, and 17 (all against a single toxin) met binder criteria, with the strongest, Cn2-B1 and Cn2-B2, binding Cn2 at single-digit nanomolar affinity. Competition assays suggest they bind the same or an adjacent epitope as antibody LR, which can neutralize Cn2. All 211 designs and data are public on Hugging Face.

## Practical use

Demonstrates the feasibility of AI designing binders against multiple hard-to-target toxins in parallel within days; the released 211 designs and binding data can be reused and improved by researchers. It is a useful reference for therapeutic discovery for neglected tropical diseases (scorpion stings) and marks the boundary that multi-toxin binder design has not yet succeeded.

## Evidence and limitations

Binding was tested only against lab-produced recombinant toxins, with neutralization not tested in cell-based (in vitro) or live-animal (in vivo) settings, so the company explicitly does not claim an antivenom. All 17 binders target only a single toxin, no multi-toxin design passed the criteria, and at publication the binders had not been verified against toxins purified from natural venom.

[Source](https://www.anthropic.com/research/claude-scorpion-toxin-binder-design)
