---
article_id: ac67a5f12ec971da5378
source_content_hash: 4de9192ddddd0493a39dfdfd5dc7b4a4bda88b65b1b81074447f212da7385dc1
source_summary_hash: 4b4e68813a655fe980caf96012916ab0ec381046359a32e04216d3bdc0428536
generated_at: '2026-11-16T06:35:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Of these, 17 met our criteria. We’re releasing all 211 designs and
  their data as a resource
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:38:05+00:00'
  input_hash: abfd111cb8a44aac38035d0b515d5ca708cb51a26cabcd94887c90163dfbe1d0
---

# How Claude designed protein binders against scorpion neurotoxins

Anthropic ran an internal research model largely autonomously in Claude Science, with one initial prompt and four follow-ups over about 64 hours, to de novo design protein minibinders against five neurotoxins (Cn2, Ts1, AaH I, AaH II, LqhIII) from scorpion species in four regions. Using 12 design tools, Claude generated 318,484 designs and screened down to 180, with the team adding 31; Adaptyv Bio and Twist Bioscience tested all 211 by SPR, and 17 (all against a single toxin) met binder criteria, with the strongest, Cn2-B1 and Cn2-B2, binding Cn2 at single-digit nanomolar affinity. Competition assays suggest they bind the same or an adjacent epitope as antibody LR, which can neutralize Cn2. All 211 designs and data are public on Hugging Face.

## Practical use

Demonstrates the feasibility of AI designing binders against multiple hard-to-target toxins in parallel within days; the released 211 designs and binding data can be reused and improved by researchers. It is a useful reference for therapeutic discovery for neglected tropical diseases (scorpion stings) and marks the boundary that multi-toxin binder design has not yet succeeded.

## Evidence and limitations

Binding was tested only against lab-produced recombinant toxins, with neutralization not tested in cell-based (in vitro) or live-animal (in vivo) settings, so the company explicitly does not claim an antivenom. All 17 binders target only a single toxin, no multi-toxin design passed the criteria, and at publication the binders had not been verified against toxins purified from natural venom.

[Source](https://www.anthropic.com/research/claude-scorpion-toxin-binder-design)
