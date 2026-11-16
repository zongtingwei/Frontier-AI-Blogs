---
article_id: 39cc649dbb615bf47b77
source_content_hash: 71f8338ab7e93b4460520af0f0a6d42c4334e26a766a9a843c1db0095ec13934
source_summary_hash: 3801b689e35e1a4202e4473c478b987f1306db9190b2223c97ac1b03df35bc43
generated_at: '2026-11-16T11:07:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieving 92%the performance of humans in similar conditions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:05+00:00'
  input_hash: 3a5bb8530fdaaeac3ef02fb8d53d4a3c77fb3c789ec6417a24884884cc414c5c
---

# Building Interactive Agents in Video Game Worlds

This DeepMind blog introduces its research framework for training multimodal interactive agents that understand fuzzy human instructions in a video game 'playhouse' environment: first establishing a behavioral prior via imitation of human-human interactions, then training a reward model from human feedback and optimizing agents with reinforcement learning. The project collected more than 25 years of real-time interactions between agents and hundreds of participants; RL-trained agents reached 92% of human performance in similar conditions in 5-minute real-time human evaluations, and after iterating the human feedback and RL cycle, agents outperformed human players on average for some complex instructions such as tower building.

## Practical use

Demonstrates a complete pipeline (imitation-feedback-RL) for training interactive agents with human preferences as reward in open-ended embodied environments; directly useful for research on human-interactive agents and alignment training methods.

## Evidence and limitations

Figures like the 92% come from the blog's reports under specific evaluation conditions and are official results of the time; the research was in its early stages and the environment was a purpose-built playhouse, so results cannot be directly generalized to real products or robotic assistants.

[Source](https://deepmind.google/blog/building-interactive-agents-in-video-game-worlds)
