---
article_id: a245276a46f4b45b7856
source_content_hash: a104a3a0a52589fd519eb2c72973774bc2aea3518f62e3f043877186b6be9a12
source_summary_hash: 9453fcd4143f609f67296c4ca58cab4657ac71ff4de44ed9eb3c469abf16f86c
generated_at: '2026-11-16T15:50:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: With AlphaProteo, we achieve 3- to 300-fold better binding affinities
  and higher experimental success rates than the best existing methods on seven target
  proteins
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: bb47b91733ca6e1fb4722e895ca7d68ab667f3002528b108302434fd0af6380e
---

# De novo design of high-affinity protein binders with AlphaProteo

This report describes Google DeepMind's AlphaProteo protein design system, which combines a generative model trained on PDB structures and sequences (including a distilled AlphaFold prediction set) with filters to screen candidate designs; given a target protein structure (with optional hotspot residues), it outputs candidate binder structures and sequences. Wet-lab validation was performed on eight structurally diverse targets (BHRF1, SARS-CoV-2 RBD, IL-7RA, PD-L1, TrkA, IL-17A, VEGF-A, TNFα): after one round of medium-throughput yeast display screening (47–172 candidates per target), seven targets succeeded with rates from 9% (TrkA) to 88% (BHRF1), with VEGF-A the first computationally designed binders achieved for that target; TNFα failed due to its flat polar interface. On affinity, the best KDs reached 80–960 picomolar for four targets and low nanomolar for three, with an overall best of 82 pM (IL7RA_70); seven targets improved on prior best designs by 3–300-fold. Functional validation showed four SC2RBD binders neutralized ancestral SARS-CoV-2 with EC50 of 89–300 nM in neutralization assays, some also neutralizing BA.1, XBB.1.5, or JN.1 variants, and GDM_VEGFA_54 inhibited VEGFR2, ERK, and AKT phosphorylation in HUVEC cells more strongly than equimolar bevacizumab. Cryo-EM structures (4.5–6.0 Å) and an X-ray crystal structure (GDM_VEGFA_71/VEGF-A, 2.65 Å, binder Cα RMSD 0.78 Å) confirmed designs matched experimental structures.

## Practical use

Provides systematic experimental benchmark data for computational binder design, enabling comparison of success rates and affinities between AlphaProteo and methods like RFdiffusion, and offering reproducible methodological details (yeast display screening, HTRF/BLI affinity measurement, AF3-based filtering thresholds such as min pae interaction <1.5, ptm binder >0.8, rmsd <2.5) for assessing applicability to one's own targets.

## Evidence and limitations

Only eight targets were experimentally validated, all designs used crystal structures as input, and SC2RBD, PD-L1, and TrkA were used in model development, so their success rates may overestimate performance on novel targets. KD measurements relied mainly on HTRF solution-phase assays with some control values differing ~10-fold from published BLI results; cell and virus experiments are limited to specific in vitro systems, the report is stated to be research-use only and not clinical, and machine learning details are omitted; flat polar interfaces like TNFα remain unsuccessful.

[Source](https://arxiv.org/pdf/2409.08022)
