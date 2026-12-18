---
article_id: 22f524cf064dacee6ccf
source_content_hash: 270b9a4a9ae30c2a02b53b2f9f6d9b513d47015e8b7dec8303b1803c47a44c0b
source_summary_hash: 5b25d4c32f944f979295bb77c11fb1ce6b7c93ccfd0acf73a8af4302ce9bb56c
generated_at: '2026-12-18T02:48:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: lets a reinforcement learning (RL) agent take account of the learning
  of others when updating its own strategy
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:56+00:00'
  input_hash: fc11fe2e8464a2379ddc5468a229726196d11f1891bdcbb6bd2aa4d7c779b2c5
---

# Learning to Model Other Minds

OpenAI and the University of Oxford introduce LOLA (Learning with Opponent-Learning Awareness), a reinforcement learning algorithm in which an agent accounts for other agents' learning when updating its own policy. By differentiating through the opponent's expected learning step, a LOLA agent shapes the opponent's learning direction to benefit its own returns. In iterated prisoner's dilemma and the coin game, LOLA agents discovered selfish yet cooperative strategies (like tit-for-tat or mostly picking up their own colored coins) that methods like Independent PPO failed to learn; the algorithm has two variants, LOLA with direct access to the opponent's policy and LOLA-OM which estimates opponent parameters from trajectories.

## Practical use

Useful for understanding how opponent modeling is implemented in multi-agent RL: differentiating through expected opponent policy-gradient updates to shape others' learning, and estimating second-order terms via the policy gradient theorem with samples to fit deep RL settings. Directly relevant for studying cooperative strategies in multi-agent games such as iterated prisoner's dilemma and the coin game.

## Evidence and limitations

LOLA relies on large batch sizes and full roll-outs for variance reduction, imposing high memory and compute costs, and can be unstable under LOLA-OM opponent modeling, which the blog says it hopes to improve. Results come only from game environment experiments with no real-world scenarios; direct LOLA requires access to other agents' policies, while LOLA-OM can only estimate opponent parameters from observed trajectories.

[Source](https://openai.com/index/learning-to-model-other-minds)
