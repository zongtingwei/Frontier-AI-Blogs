# Learning to play Minecraft with Video PreTraining

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-23

The study proposes Video PreTraining: an inverse dynamics model is trained on a small set of videos with synchronized actions, then used to label a large set of web videos with actions for behavioral cloning of keyboard and mouse control. A Minecraft model trained on 70,000 hours of labeled video learned behaviors like chopping wood and crafting tables; after RL fine-tuning with staged item rewards, it successfully crafted a diamond pickaxe in 2.5% of 10-minute episodes, showing video behavioral priors help on long-horizon tasks.

## Practical use

Offers a reusable approach for training agents from videos without action labels and supports comparing behavioral pretraining against RL from random initialization.

## Evidence and limitations

Experiments were only in Minecraft, with general computer operation left as future work; the diamond pickaxe result depends on fine-tuning and staged rewards, and the success rate does not indicate reliable mastery of the task.

[Source](https://openai.com/index/vpt)
