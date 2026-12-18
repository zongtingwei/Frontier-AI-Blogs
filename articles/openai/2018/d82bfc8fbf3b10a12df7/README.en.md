# Ingredients for robotics research

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-02-26

OpenAI released eight open-source robot simulation environments built on MuJoCo and Gym (four on the Fetch platform, four on ShadowHand), along with a Baselines implementation of Hindsight Experience Replay (HER), all drawn from its past year of research and used to train models that work on physical robots. The environments use sparse rewards by default (-1 for not achieving a goal, 0 for success), with a dense-reward version also available per environment. Experiments show DDPG + HER substantially outperforms other configurations under sparse rewards, successfully learning a policy, while plain DDPG largely fails to learn.

## Practical use

The environments can be used directly in Gym as goal-oriented manipulation tasks that are harder than older MuJoCo continuous-control environments. The post also lists nine research directions for improving HER (such as automatic hindsight goal selection, unbiased HER, and combining HER with HRL or on-policy algorithms) as research topic ideas, and documents goal-environment compatibility changes to the Gym API and code usage.

## Evidence and limitations

The reported results are evaluations in simulation; OpenAI states it has used these environments to train models that work on physical robots, but the post gives no specific real-robot data. The conclusions come from DDPG+HER comparison experiments on this release's task set and do not necessarily generalize to other RL settings.

[Source](https://openai.com/index/ingredients-for-robotics-research)
