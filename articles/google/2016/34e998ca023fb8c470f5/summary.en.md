---
article_id: 34e998ca023fb8c470f5
source_content_hash: e06d28bfc982433ed58a35a40cae764f87b2522411efe9c750c41e628536c5ed
source_summary_hash: aed6cc17a91beaf03367aa437d604a245fe144430e09df32a64a7b7ae48a2154
generated_at: '2026-11-16T11:20:46+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: DQN achieved human-level performance in almost half of the 50 games
  to which it was applied
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:20:46+00:00'
  input_hash: 5f6f0e04be9f653de82f17bd6d6b820129f3ee04b5b473d4d2c1054dcaa2bae7
---

# Deep Reinforcement Learning: From DQN to AlphaGo

The blog surveys deep reinforcement learning agents that learn from raw pixels and rewards. DQN used a Q-network with stored experiences and random replay to stabilize training, reaching human-level performance in almost half of 50 Atari games; later improvements increased mean Atari scores by 300% and achieved human-level performance in almost all games. A3C ran parallel agents across CPU threads with a shared model, reducing training time and resource use and reaching human-level performance on many Labyrinth tasks, while DPG and related methods addressed continuous control. AlphaGo combined self-play-trained value and policy networks with tree search, first defeating a professional player in October 2015 and beating Lee Sedol 4–1 in March 2016.

## Practical use

This is a historical index to early deep reinforcement learning methods, distinguishing experience replay, asynchronous policy learning, continuous control, and self-play with search across Atari, 3D navigation, robotics, and Go benchmarks.

## Evidence and limitations

The official contemporary overview reports results mainly from games and simulated control benchmarks, which do not establish general real-world capability. The 300% figure concerns mean Atari scores, and Gorila and A3C resource comparisons depend on their respective setups.

[Source](https://deepmind.google/blog/deep-reinforcement-learning)
