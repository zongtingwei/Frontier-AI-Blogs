---
article_id: acd6abaea30b308f49a4
source_content_hash: f9dd58bdbd39c506557a82c7581aff9be3b5ffa32a4251e8fed41ea2e1991d2f
source_summary_hash: 73f913957e879ef18fc93f56ca97470fa965c66277da85035743171344337fd1
generated_at: '2026-12-19T06:35:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: test time you only get about 18 hours (1 million timesteps) on each
  never-before-seen level
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:02+00:00'
  input_hash: 0c53dc4985f395c7ed64329d7d79f535bab94366fc6a8dec444ac1f4c1a1cbf8
---

# OpenAI Retro Contest: Testing RL Generalization with Sonic the Hedgehog

OpenAI announced a transfer learning competition (April 5 to June 5, 2018) where participants trained on levels from Sonic the Hedgehog games and were evaluated on never-before-seen custom levels, with only about 18 hours (1 million timesteps) of budget per test level. Official baselines showed that even with transfer learning, RL algorithms remained far below human performance; pretraining plus fine-tuning roughly doubled PPO's scores on test levels. OpenAI also released the Gym Retro platform (30 SEGA Genesis and 62 Atari 2600 games), a technical report, retro-baselines code, and a dataset of human playthrough recordings.

## Practical use

Useful for understanding how RL generalization benchmarks were designed at the time, the PPO transfer learning baseline results, how to integrate with Gym Retro, and approaches like sampling random start states from human recordings or imitation learning.

## Evidence and limitations

The content reflects the state of the 2018 contest, and Gym Retro was in beta. Baseline results cover only Rainbow DQN, PPO, JERK, and human comparisons, with algorithms far below human performance; the transfer learning conclusion is limited to PPO on this benchmark and does not generalize to other tasks.

[Source](https://openai.com/index/retro-contest)
