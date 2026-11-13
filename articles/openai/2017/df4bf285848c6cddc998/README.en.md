# Learning with opponent-learning awareness

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-09-13

The abstract proposes LOLA, adding to the policy update a term accounting for the impact of one agent's policy on other agents' expected parameter updates, in order to shape opponent learning. Experiments report two LOLA agents forming tit-for-tat cooperation in the iterated prisoner's dilemma, converging to the Nash equilibrium in the repeated matching-coins game, and achieving the highest average returns in a prisoner's dilemma round robin. The study also extends policy gradient estimators to apply the method with recurrent policies and opponent modeling in gridworld social dilemmas.

## Practical use

It provides an update rule and multiple game evaluations for studying non-stationary multi-agent training, helping distinguish cooperation, equilibrium convergence, and adversarial returns.

## Evidence and limitations

The abstract gives no concrete numbers, control configurations, or statistical uncertainty; the robustness-to-exploitation and highest-return claims apply only to the described methods and experiments and cannot be generalized to all opponents.

[Source](https://openai.com/index/learning-with-opponent-learning-awareness)
