---
article_id: df4bf285848c6cddc998
source_content_hash: af423046360bf76255a931b1a3e4a173a7d90c0014c3b1c7e31806da4d1aad2a
source_summary_hash: c92225c7f18ae83c02485536a9ffeae9c8968a22702671d1b5a0dea900e336d7
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The LOLA learning rule includes a term that accounts for the impact
  of one agent's policy
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 4d2a792652a317b440ce9e2fe74c9ba175b3142aef0fbecbe6bd46432824142f
---

# Learning with opponent-learning awareness

The abstract proposes LOLA, adding to the policy update a term accounting for the impact of one agent's policy on other agents' expected parameter updates, in order to shape opponent learning. Experiments report two LOLA agents forming tit-for-tat cooperation in the iterated prisoner's dilemma, converging to the Nash equilibrium in the repeated matching-coins game, and achieving the highest average returns in a prisoner's dilemma round robin. The study also extends policy gradient estimators to apply the method with recurrent policies and opponent modeling in gridworld social dilemmas.

## Practical use

It provides an update rule and multiple game evaluations for studying non-stationary multi-agent training, helping distinguish cooperation, equilibrium convergence, and adversarial returns.

## Evidence and limitations

The abstract gives no concrete numbers, control configurations, or statistical uncertainty; the robustness-to-exploitation and highest-return claims apply only to the described methods and experiments and cannot be generalized to all opponents.

[Source](https://openai.com/index/learning-with-opponent-learning-awareness)
