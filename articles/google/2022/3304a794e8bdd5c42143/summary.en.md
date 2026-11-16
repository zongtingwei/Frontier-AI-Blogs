---
article_id: 3304a794e8bdd5c42143
source_content_hash: c74fb50fca2d571c36366ebc576cdccde5e97b311e183ddac6b580e3b9d17e18
source_summary_hash: 21ccaab71ee1beb2d0927c7d04a5a3839eeabf17f749af17ab0b8bdf2662613a
generated_at: '2026-11-16T15:50:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: catastrophic forgetting is prevented by instantiating a new neural
  network (a column) for each task
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 6132d76eb6cd01161a737bba1e7ee1d68869ee9ac669f31492021ca691129ecb
---

# Progressive Neural Networks: continual learning and transfer via progressive columns

Progressive Networks instantiate a new column per task, freezing old columns and using nonlinear lateral adapter connections to extract useful features from prior columns, preventing catastrophic forgetting by architecture. Evaluated with A3C across three RL domains: Pong variants, a random sequence of Atari games, and the 3D Labyrinth maze. Transfer scores: a two-column Pong network averaged 209% (vs. 100% single-column baseline and 181% full fine-tuning), Labyrinth reached 491%; on Atari, 8 of 12 target tasks showed positive transfer versus 5 of 12 for a pretrain-finetune baseline. The report also introduces average Fisher sensitivity (AFS) and perturbation analysis (APS) to localize where transfer occurs, finding it in both low-level perceptual and high-level control layers, with positive transfer at a balance between relying on source features and learning new ones. An appendix shows effective capacity utilization of new columns declines as columns grow, with quadratic parameter growth.

## Practical use

A classic reference for continual learning and multi-task RL: how column freezing plus lateral connections avoid forgetting, how Fisher sensitivity analysis locates where transfer happens, and engineering details for lateral adapters with dimensionality reduction.

## Evidence and limitations

It is a Google DeepMind research paper (arXiv:1606.04671); experiments are limited to A3C RL environments (Pong variants, Atari, Labyrinth). Parameters grow quadratically with task count, task labels must be known at inference to select columns, and the authors leave compression, pruning, and task identification to future work; conclusions reflect the experiments of that time, not current effectiveness in other settings.

[Source](https://arxiv.org/pdf/1606.04671)
