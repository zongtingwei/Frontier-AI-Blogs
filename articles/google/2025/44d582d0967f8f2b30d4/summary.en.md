---
article_id: 44d582d0967f8f2b30d4
source_content_hash: 7a6dd27f71dd5f208087322c69721d403a65a67e18c1da0189b4f28813de5155
source_summary_hash: d3d1cfbb7c0af0938368cafc7af83d6179c48a1454abb64cfcf55086ea6feb74
generated_at: '2026-11-16T11:05:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: predicts thousands of molecular properties characterising its regulatory
  activity
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:45+00:00'
  input_hash: 75bf079eb7d76b3b32350f4e9218cdf55689e1b7af2b483fbcd6c893cc5e9bc8
---

# AlphaGenome: a DNA sequence model for interpreting regulatory variants

The blog introduces AlphaGenome, a DNA sequence model that takes inputs up to 1 million base-pairs and predicts thousands of molecular properties characterizing regulatory activity, with efficient variant scoring. Its architecture combines convolutional and transformer layers, trained on data from public consortia including ENCODE, GTEx, 4D Nucleome, and FANTOM5. According to the blog, it outperformed the best external models on 22 of 24 single-sequence evaluations and matched or exceeded them on 24 of 26 variant-effect evaluations; a January 2026 update notes the research was published in Nature with code released.

## Practical use

Non-commercial researchers can use the AlphaGenome API to assess a variant's effects on splicing, expression, and other regulatory modalities in a single call, speeding up disease-mechanism hypothesis generation; the blog's T-ALL case study predicted TAL1 activation, replicating a known disease mechanism.

## Evidence and limitations

The model has not been designed or validated for personal genome prediction or clinical use; predictions are research-only. Capturing very distant regulatory elements over 100,000 letters away remains a challenge, and molecular predictions do not give the full picture of how variants lead to complex traits or diseases.

[Source](https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome)
