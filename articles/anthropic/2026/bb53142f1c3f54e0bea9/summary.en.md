---
article_id: bb53142f1c3f54e0bea9
source_content_hash: c2f3b946ae87da66352b1455cabc816cfa1caf3a65df9958d19239d46929d982
source_summary_hash: 946ff41088694725eaa43f9afdefca1a94efc322747a9363884280699aefa084
generated_at: '2026-11-13T15:21:24+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: mice treated with the tetravalent construct developed about twice the
  peak force
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:37:02+00:00'
  input_hash: 296f59bf9dd40dd1e42033c20f04b63fb767ca99887c7def67d57d29577da034
---

# Preclinical Characterization of a Bispecific Bridging Antibody for the Treatment of LAMA2-Related Congenital Muscular Dystrophy

This unreviewed technical report from Anthropic/Mithril Medicine, dated October 26, 2026, proposes bridging laminin-α4 (laminin-411) and β-dystroglycan (β-DG) with a bispecific antibody to restore basement membrane anchoring in laminin-α2-deficient muscle, and characterizes murine 1+1 CrossMab and humanized 2+2 IgG-scFv tool molecules, both with SPR dissociation constants of 0.5–4 nM for β-DG and LAMA4. In cell assays, the 2+2 format with two N-terminal β-DG Fabs and LAMA4 arms downstream of Fc showed the strongest bridging (EC50 approximately 2.4–9.7 nM), whereas formats such as 1+2 with β-DG arms downstream of Fc had restricted binding; in dyW mice, 1+1 CrossMab remained recoverable from gastrocnemius muscle several days after the last dose at concentrations above those required for in vitro bridging (mean 4.3 µg/g with 50 mg/kg weekly and 8.9 µg/g with 72 mg/kg twice weekly), while a pilot study using nominally equimolar doses (0.50 µmol/kg) twice weekly found evoked triceps peak force approximately 1.95 times the vehicle value with 2+2 at 100 mg/kg (95% CI 1.51–2.51; litter-based analysis P=0.057), approximately twofold body-weight-adjusted grip strength, no detectable benefit with 1+1 CrossMab at 72 mg/kg, and 1.31-fold peak force with the AAV9 mini-agrin positive control. The report also describes using Claude within one week to turn 341 pages of production data for 113 bispecific constructs into an assay plan spanning five CROs, with a median initial response time of 96 seconds and several errors either caught by human reviewers or left unresolved.

## Practical use

The report illustrates a proof-of-concept pathway for bridging antibodies in LAMA2-CMD, covering the rationale for β-DG×LG4-5 targeting, how antibody valency and arm placement affect bridging, methods for measuring muscle exposure and pharmacokinetics, and coordination of large-panel bispecific screening across CROs. Its frank discussion of pilot-study limitations—no randomization or blinding, litter-based P=0.057, and multiple comparisons across endpoints—provides practical guidance for subsequent animal studies.

## Evidence and limitations

This unreviewed, exploratory preclinical work does not constitute clinical evidence: mouse efficacy came from a nonrandomized, unblinded pilot with sequential enrollment and only 4–7 survivors per group available for testing; the 2+2 group was tested 126–161 days later than the other groups and experienced a housing-facility move, peak force correlated with testing date (Spearman ρ=0.53, P=0.007), and multiple comparisons could yield false positives; 2+2 muscle exposure and anti-drug antibodies were not measured, safety was not assessed, and the simplified in vitro adhesion assay lacked some controls. The authors state that confirming the hypothesis requires a concurrent, blinded replication including unlinked parental IgGs and evidence of target engagement and basement membrane stability; peripheral neuropathy in the mouse model is rarely manifested in patients, limiting extrapolation to humans, and Claude compiled the workspace sections about its own contribution, creating a risk of bias.

[Source](https://www-cdn.anthropic.com/52e1f5d50c47ca3818f56704c27cf19e59b62e77.pdf)
