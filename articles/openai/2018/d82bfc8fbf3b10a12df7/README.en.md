# Ingredients for robotics research

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-02-26

The article introduces eight robotics simulation environments based on Fetch and Shadow Hand, plus a Baselines implementation of Hindsight Experience Replay (HER). HER replays failed trajectories with the goals actually achieved, giving agents learning signal from sparse rewards; the team reported that DDPG with HER performed well on most new tasks. The article also suggests follow-up research directions including goal selection, bias correction, and multi-step returns.

## Practical use

Provides environments, interfaces, and relabeling ideas for goal-conditioned RL; the suggestions can inform experiments on sparse rewards and sample efficiency.

## Evidence and limitations

Main comparisons come from simulated tasks; although models trained in these environments were reportedly used on a physical robot, detailed real-robot validation is not described. HER's goal substitution introduces distribution bias, was at the time mainly suited to off-policy algorithms, and the follow-up directions remain suggestions.

[Source](https://openai.com/index/ingredients-for-robotics-research)
