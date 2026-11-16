---
article_id: 9e372d36f6105a60d97f
source_content_hash: 3b1c64871fe89bcdf5cb22cbde40a539a054cd7f2a8519bd9b257a2eae81655d
source_summary_hash: a3aa220f2719bd9e7498af7fa193b08c4aa5c479606144c7370cb17e6557b933
generated_at: '2026-11-16T11:05:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: UNREAL is able to learn over 10x faster than our previous best A3C
  agent
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:46+00:00'
  input_hash: f7af1c0b530837a11b9f0f3b6382612e5c149bfacdd9ce794c7e4c6b91252222
---

# UNREAL agent: speeding up reinforcement learning with unsupervised auxiliary tasks

The blog introduces the UNREAL (UNsupervised REinforcement and Auxiliary Learning) agent, which augments A3C with two auxiliary tasks: pixel control, learning how actions affect the screen to derive useful visual features, and reward prediction, predicting onset of immediate rewards from short historical contexts with rewarding and non-rewarding histories presented equally to handle sparse rewards. Across 13 Labyrinth levels, UNREAL learns over 10x faster than the previous best A3C agent, reaching 87% of expert human performance with super-human performance on some levels; on 57 Atari games it averages 9x human performance.

## Practical use

Gives RL researchers a concrete method for improving learning speed and final performance via auxiliary tasks; the paper's pixel-control and reward-prediction designs can inform agent training. Paper link provided.

## Evidence and limitations

Results come from DeepMind's own Atari and Labyrinth evaluations, limited to games and 3D simulation; the blog reports no results in other domains.

[Source](https://deepmind.google/blog/reinforcement-learning-with-unsupervised-auxiliary-tasks)
