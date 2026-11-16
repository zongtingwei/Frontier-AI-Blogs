---
article_id: 64ca5d85c0fd2491a26f
source_content_hash: 3dda4309be9b9da61eb60806709ae9903ab633960a271b511e7b247e1bf8b5c2
source_summary_hash: 8d786c8c34fe17ad958b1e73bd6f84626157753703d28fa41bc4d5c4babba54a
generated_at: '2026-11-16T11:06:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves super-human performance in the ten hardest exploration Atari
  games
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:37+00:00'
  input_hash: e40e969f0c79ca89b7b788c206201da7a7802d355a9e238093fd565f5cea8977
---

# BYOL-Explore: Exploration with Bootstrapped Prediction

The blog introduces BYOL-Explore, a curiosity-driven exploration agent inspired by BYOL. It learns a world representation by predicting its own future representation and uses representation-level prediction error as intrinsic reward to train an exploration policy, learning world representation, dynamics, and exploration policy together. On DM-HARD-8, a suite of visually complex, hard-exploration 3D tasks, it outperformed RND and ICM in mean capped human-normalised score (CHNS); it achieved super-human performance on the ten hardest exploration Atari games with a simpler design than Agent57 and Go-Explore.

## Practical use

Useful as a reference for a simple scheme using representation prediction error as intrinsic reward; the blog reports that a single network trained across all DM-HARD-8 tasks made progress without human expert demonstrations, relevant to hard-exploration research.

## Evidence and limitations

Results are the blog's self-reported evaluations at the time, limited to DM-HARD-8 and a subset of Atari games; the blog acknowledges the method does not yet apply to highly stochastic environments and would need a probabilistic world model.

[Source](https://deepmind.google/blog/byol-explore-exploration-with-bootstrapped-prediction)
