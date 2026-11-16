---
article_id: 765fa28d9b56989181a3
source_content_hash: e07cdce082800f3dbe8af3a4739b4b3c8a1b50066aae840c6cbc57a69f1f3d57
source_summary_hash: e423e669cf65f6be7c17e9240a10309e63c3cc55bce583aa12256aaac75ec49a
generated_at: '2026-11-16T11:05:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 3 to 300 times better binding affinities than the best existing methods
  on seven target proteins
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:48+00:00'
  input_hash: 7b1792170f0d4870487314dca6b9e4627bffc97103b5d3eb882fdb986a520e93
---

# AlphaProteo: Generating Novel Proteins That Bind Target Molecules

The blog introduces AlphaProteo, Google DeepMind's first AI system for designing protein binders. Trained on Protein Data Bank data and over 100 million AlphaFold-predicted structures, it generates candidate binders given a target structure and preferred binding sites. Across seven tested targets (including VEGF-A and SC2RBD), it achieved higher experimental success rates and best affinities 3 to 300 times better than prior methods; for BHRF1, 88% of candidates bound successfully in wet-lab tests. Francis Crick Institute groups confirmed some SC2RBD binders prevent SARS-CoV-2 from infecting cells.

## Practical use

Protein design and experimental biology researchers can assess the reported performance benchmarks and wet-lab validation workflow for potential use in drug discovery, biosensors, and related directions.

## Evidence and limitations

Results were validated in wet-lab experiments on seven targets only; the system failed to design successful binders for an eighth target, TNFɑ. Strong binding is only the first step toward practical applications, and the blog notes substantial bioengineering obstacles remain, with no clinical results involved.

[Source](https://deepmind.google/blog/alphaproteo-generates-novel-proteins-for-biology-and-health-research)
