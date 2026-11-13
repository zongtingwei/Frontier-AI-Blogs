# Procgen and MineRL Competitions

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-06-20

The article introduces two NeurIPS 2020 competitions OpenAI co-organized: Procgen evaluates sample efficiency and generalization under a fixed environment-interaction budget across 16 public environments and 4 secret test environments. MineRL requires agents to obtain a diamond in Minecraft from pixel inputs, limited to 8 million simulator samples and four days of single-GPU training, with over 60 million frames of human demonstrations provided. Organizers planned to retrain finalists' leading models from scratch to verify resource constraints.

## Practical use

Serves as a reference for designing RL evaluations: combining unseen environments, fixed resource budgets, human demonstrations, and organizer retraining to test algorithmic efficiency and generalization.

## Evidence and limitations

The article is a competition announcement with no 2020 final results reported; performance in game environments does not directly demonstrate real-world task performance, and the pickaxe result cited comes from the 2019 competition.

[Source](https://openai.com/index/procgen-minerl-competitions)
