---
article_id: f2da50172fdbd808711e
source_content_hash: 042d98d6aff42a765c7ebae4b02aa6323c9ea70d7a9151f8f1601e8c9b61f192
source_summary_hash: 766d6490d5aa04c518a850fa6e27e4a1b28f9d1fa7f29ae13ca06335f810d8ef
generated_at: '2026-12-18T02:48:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the agent plays a sequence of games starting from carefully chosen
  states from the demonstration
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:50+00:00'
  input_hash: 1a8eb6329925ce069443711b711de4b040c7b8d2770b1f9f8ba144154aae7829
---

# Learning Montezuma's Revenge from a single demonstration: a demonstration state-reset curriculum method

OpenAI's blog describes training an agent on the Atari game Montezuma's Revenge from a single human demonstration, achieving a score of 74,500, above previously published results. Each RL episode starts from a state reset to a point in the demonstration: PPO first learns near the demonstration's end, and once the agent matches or exceeds the demonstrator's remaining score in at least 20% of rollouts, the start point is progressively moved back toward the game's beginning until the agent completes the game from the initial state without the demonstration. This decomposes exploration into a curriculum of short action-sequence subtasks, reducing learning time from exp(N) to linear in N.

## Practical use

Useful for understanding how demonstration-based state resets can build a curriculum that separates and simplifies exploration and learning in RL. The method directly optimizes game score rather than imitating the demonstration, avoiding overfitting to suboptimal play; the blog also compares against DeepMind's imitation learning approach and shares hyperparameter tuning experience, such as PPO entropy coefficients.

## Evidence and limitations

Results are limited to Montezuma's Revenge and similar specific Atari games; the method requires resetting the environment to arbitrary states and access to the demonstration's full game state, which imitation learning methods do not need. The method failed to find effective curriculum training hyperparameters on games like Gravitar and Pitfall, runs show large random variance with some not converging, and generalization remains weaker than humans under perturbation tests: an average of 10,000 points under sticky-action testing and 8,400 under a 1% random-action test.

[Source](https://openai.com/index/learning-montezumas-revenge-from-a-single-demonstration)
