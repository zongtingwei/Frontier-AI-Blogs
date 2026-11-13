---
article_id: acd6abaea30b308f49a4
source_content_hash: 7e8033eb410b910d8b0e64787bdb1cd095837c2e286cd1f6672673c9090e3427
source_summary_hash: 030a567e6b489e7dbd34453226b1a7b971291866c33f46eb0b73d16187fe42f2
generated_at: '2026-11-13T10:51:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Instead, our contest tests an algorithm on previously unseen video
  game levels.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:59+00:00'
  input_hash: 1027a84f8ed059c2bace718d49f8c437a1fa489ec83f8a52c9b7ebc13667dc08
---

# Retro Contest

The article introduces the Retro Contest, launched at the time to evaluate reinforcement learning's ability to learn quickly from prior experience, using Sonic training levels and unseen custom test levels. Each test level allowed roughly one million timesteps, or eighteen hours of game interaction; the team reported that pretraining plus fine-tuning nearly doubled PPO's score, though it still fell well short of humans. Accompanying releases included the initial Gym Retro, algorithm baselines, and human playthrough records.

## Practical use

Offers an evaluation approach distinguishing memorization of training environments from adaptation to new tasks, plus experimental resources for research on transfer learning, demonstration learning, and exploration.

## Evidence and limitations

It mainly tests level transfer within the same game series and cannot directly represent cross-game or real-world generalization. Exploits like score farming and wall-clipping also show that reward scores do not necessarily correspond to normal game completion.

[Source](https://openai.com/index/retro-contest)
