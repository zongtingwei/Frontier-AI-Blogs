---
article_id: 881e79a7db84e4ddaf62
source_content_hash: 6868d9708b1b27c018b2d03ca7aedfd3b1b81f558eece612a38a132ac873ded0
source_summary_hash: 4202aa5872c4883e86fe657f2147ed57b074cba94c4e90fc4bd97174d6679e6c
generated_at: '2026-12-18T02:48:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our team of five neural networks, OpenAI Five, has started to defeat
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:50+00:00'
  input_hash: 50fa9f42ded30d5294cdf8dead624608a48fb748710e6ae67bee715173b9d1f9
---

# OpenAI Five: Five Neural Networks Beat Amateur Human Teams in Dota 2

The blog reports that OpenAI Five, a team of five neural networks, has begun defeating amateur Dota 2 human teams under constrained conditions, with a goal of challenging top professional players in August that year using a restricted hero pool. The system self-plays the equivalent of 180 years of games per day, trained with scaled-up Proximal Policy Optimization on 256 GPUs and 128,000 CPU cores, using a separate LSTM per hero, with no human data or search. The blog claims this shows reinforcement learning can achieve long-horizon planning at large compute scale without fundamentally new algorithms, while noting limitations: no invisibility heroes, only five invulnerable couriers, and last-hitting skill around the median Dota player level.

## Practical use

Readers can learn the four difficulties of Dota 2 as an AI benchmark (long horizon, partial observability, high-dimensional action and observation spaces) and the corresponding technical solutions, including gamma decay with a five-minute half-life, randomized training, playing 20% of games against past versions to prevent strategy collapse, the team spirit hyperparameter coordinating the five networks, and the Rapid general RL training system's rollout/optimizer architecture—useful reference for large-scale self-play training.

## Evidence and limitations

The win record only covers amateur, semi-pro, and internal company teams under restricted rules; top professional players were not beaten. The AI reads structured game state directly rather than pixels, and its operation speed and reaction time (~80ms) exceed human capabilities, so conditions are not fully equivalent to humans. The goals and roadmap (e.g., preparing for The International) were only plans at the time; the blog does not report final results.

[Source](https://openai.com/index/openai-five)
