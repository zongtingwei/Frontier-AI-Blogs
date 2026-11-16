---
article_id: 1d47e1d7c6f41214a81c
source_content_hash: 567c82d3a71298ed17f326b26dd4f5d8c22972858613911cb979173d242b88be
source_summary_hash: bfd7ab5f1ee3be8a670b0c410295c5a8324b4883d9892bd4cca44c7e9f12bfb3
generated_at: '2026-11-16T11:06:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: EigenGame finds the principal components in a matter of hours for hundred-terabyte
  datasets comprising millions of features or billions of rows.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:27+00:00'
  input_hash: 50f97526c8fd134e3fb16b653834439825e751ec5076138807379276498f6a2c
---

# EigenGame: Reformulating PCA as a Multi-agent Game

This blog introduces EigenGame, DeepMind's Outstanding Paper Award winner at ICLR 2021, which recasts principal component analysis (PCA) from a single-agent optimization problem into a multi-agent game: each player controls an eigenvector, with utilities combining variance maximization and alignment penalties, and the game's Nash equilibrium is the PCA solution. Players update independently and in parallel, so the algorithm distributes across dozens of Google Cloud TPUs and finds principal components within hours on hundred-terabyte datasets with millions of features, with update rules connected to Hebbian learning.

## Practical use

Provides a parallelizable new approach to large-scale PCA/SVD computation and a concrete mechanism-design case for building multi-agent utilities and updates.

## Evidence and limitations

Scalability claims are based on experiments on specific hardware (TPUs) at the time; the blog gives no full comparison against traditional PCA algorithms, and details require the original paper and follow-up EigenGame Unloaded.

[Source](https://deepmind.google/blog/game-theory-as-an-engine-for-large-scale-data-analysis)
