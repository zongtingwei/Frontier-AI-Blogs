---
article_id: 143c4ee44ca07f984968
source_content_hash: 8fd098a2c3fe05182fe6d4108946cf1a2a2affff3d4beccc9d7293c4d5b1fa3f
source_summary_hash: 64c58d9b726aa2f28d47b7000f2e24ffeedbc5e602afe7ecdf246645feaf030b
generated_at: '2026-11-16T11:05:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: learns to play simply by playing games against itself, starting from
  completely random play
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:56+00:00'
  input_hash: 5ad094ccc24a3f972640ed746ff34ae55e6fd6bc2e867770de0de3e4c5ea4a69
---

# AlphaGo Zero: starting from scratch without human knowledge

The blog describes AlphaGo Zero, published in Nature: unlike previous versions, it does not learn from human games but trains purely by self-play from completely random play, using a single neural network combined with a search algorithm and iteratively retraining itself. According to the official report, after three days of self-play it defeated the previously published version that beat Lee Sedol by 100 games to 0, and after 40 days surpassed 'Master', the version that beat Ke Jie, reaching an Elo above 5000; during training it also discovered unconventional strategies and new moves. The blog suggests similar techniques could, if applied to structured problems such as protein folding, energy reduction or new materials, benefit society.

## Practical use

Explains the key design of tabula-rasa self-play reinforcement learning (single network, no hand-engineered features, no rollouts) and its experimental results; a classic case study for learning without human priors.

## Evidence and limitations

Match results and Elo figures are from the official report and are limited to Go, a fully information-symmetric perfect-information game; extensions to protein folding and other domains are the authors' outlook and were not experimentally validated in this work.

[Source](https://deepmind.google/blog/alphago-zero-starting-from-scratch)
