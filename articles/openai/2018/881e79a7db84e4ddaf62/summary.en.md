---
article_id: 881e79a7db84e4ddaf62
source_content_hash: 27d75c02393df7daeabd70acc45b63beac676405eb4056ec340a937b74b30bed
source_summary_hash: 308f00e880c8048982894aa93976b9ef9d59d7b861ab13479da69c7c633e4bc1
generated_at: '2026-11-13T10:50:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: OpenAI Five plays 180 years worth of games against itself every day,
  learning via self-play.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: a984c6ad7ea7bf708e42428d59fc2b7d6ac3eeaabbce63aca2e51106ed766d5c
---

# OpenAI Five

The article describes OpenAI Five, a team of five neural networks trained via large-scale PPO self-play without human game data, which under restricted rules defeated amateur teams and won some semi-pro practice matches. Each hero gets a separate LSTM, and the system learns cooperation and long-term strategy through reward design, training randomization, and gradually increasing team reward weight. Challenging top professional teams remained a goal at the time, and the article does not report achieving it.

## Practical use

A concrete case study for long-horizon reinforcement learning, multi-agent cooperation, and distributed training, also showing how historical opponent sampling and environment randomization aid exploration.

## Evidence and limitations

Results come from matches with restricted heroes and game mechanics; item builds, skill leveling, and courier management still involve scripting. The system reads game state directly and reacts faster than humans, so the results cannot demonstrate full professional-level play or generalization to real-world tasks.

[Source](https://openai.com/index/openai-five)
