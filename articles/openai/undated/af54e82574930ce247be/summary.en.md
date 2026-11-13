---
article_id: af54e82574930ce247be
source_content_hash: 83ea1cd6035fc2dd5154214b4049eb440df8a82d7cf1413a8c8de522d452f1d1
source_summary_hash: 159a2be77f6d1bb643254e8ce706adfa5614f537044a093c691eb05b7632d802
generated_at: '2026-11-13T15:53:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Our experiments show that the exploration strategy achieves improved
  learning performance
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: c319c5a8fc7f4f8a158e1c9fe6949bfa956461fcaa193e84d93accbad7088566
---

# Upper Confidence Bound Exploration with Q-Function Ensembles

The report proposes a deep reinforcement learning exploration method that approximates a posterior over the optimal Q-function using independently initialized network heads with shared convolutional layers, trained with experience replay and Double DQN target networks; beyond an ensemble majority-vote baseline, it constructs an upper confidence bound (UCB) from each action's mean Q-value plus a weighted standard deviation to favor valuable or uncertain actions. Experiments used 10 heads and an exploration weight of 0.1, training for 40 million frames per game with two runs on each of 49 Atari games; using the maximum mean reward over 100 consecutive episodes, the report states that UCB achieved the highest score among four methods on 30 games, while ensemble voting also beat Double DQN and Bootstrapped DQN on most games. UCB outperformed published A3C+ results on 28 games despite A3C+ having trained for 200 million frames, although training conditions differed; an additional InfoGain reward encouraged exploration through disagreement among the networks' action distributions, but its benefits depended on the game and temperature parameter and were not consistent.

## Practical use

The study provides a reference for discrete-action reinforcement learning exploration, comparing majority voting with a mean-plus-uncertainty bonus to distinguish the contributions of ensembling and the exploration rule. Appendix hyperparameters and per-game results can inform replication experiments.

## Evidence and limitations

Evidence is limited to Atari, with only two runs per game and main-table scores based on the best rolling window during training. Both the Q-function posterior and UCB are approximate, with no demonstrated theoretical coverage guarantee for deep-network confidence bounds, and differing training budgets prevent conclusions about universal superiority or real-world performance.

[Source](https://arxiv.org/pdf/1706.01502)
