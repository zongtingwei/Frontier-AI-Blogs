# Learning to play Minecraft with Video PreTraining

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-23

OpenAI proposed Video PreTraining (VPT), a semi-supervised imitation learning method: an inverse dynamics model (IDM) is trained on a small set of contractor data labeled with keyboard and mouse actions, then used to label 70,000 hours of web video for behavioral cloning. The resulting VPT foundation model learned skills like chopping trees and crafting planks and a crafting table; after behavioral cloning fine-tuning it could craft wooden and stone tools, and after reinforcement learning fine-tuning it crafted a diamond pickaxe in 2.5% of 10-minute episodes—the first computer agent to craft diamond tools in Minecraft, a task skilled humans average over 20 minutes (24,000 actions) to complete.

## Practical use

Shows how to use an IDM to label unlabeled video for large-scale behavioral priors and the full pipeline combining behavioral cloning with RL fine-tuning; OpenAI also released the contractor data, Minecraft environment, model code, and weights for reproduction or the MineRL NeurIPS competition.

## Evidence and limitations

Results are validated only in Minecraft; applications to other domains (e.g., computer operation) are the authors' analogical speculation based on open-endedness and native human interfaces. The 2.5% diamond pickaxe success rate is far from reliable mastery, and the post reflects the models and open resources as of 2022.

[Source](https://openai.com/index/vpt)
