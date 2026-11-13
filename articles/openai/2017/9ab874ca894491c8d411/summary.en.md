---
article_id: 9ab874ca894491c8d411
source_content_hash: 0581225b0521bed4fc0548a13ec8feff20d53b90dbcd023effd286a8f3ee32ca
source_summary_hash: bf904b7b306ef177bdbdeb550a1d3b9a680e51d50172ec5dca573dbfb74230b7
generated_at: '2026-11-13T10:56:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: PPO strikes a balance between ease of implementation, sample complexity,
  and ease of tuning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: e229d1be2629ef0d6562bf046dd7b47af1cddbd969161d0f7001541e6a4bcdef
---

# Proximal Policy Optimization

The article introduces PPO, which balances ease of implementation, sample efficiency, and tuning cost by controlling how much the policy changes between updates. Compared with an earlier version using an adaptive KL penalty, the new objective supports stochastic gradient descent and removes the penalty's adaptive tuning. OpenAI reported it leading on continuous control benchmarks and approaching the more complex ACER on Atari, released parallel implementations of PPO and TRPO, and later stated the GPU-based PPO2 was roughly three times faster on Atari.

## Practical use

Useful for understanding why the size of policy updates affects training stability and for weighing complexity, sample efficiency, and speed when choosing reinforcement learning baselines.

## Evidence and limitations

The performance and speed comparisons reflect tests and implementations at the time of publication. The provided text omits the objective function itself, so the algorithm cannot be reconstructed from it alone, and the historically default algorithm should not be assumed to be the current state of the art.

[Source](https://openai.com/index/openai-baselines-ppo)
