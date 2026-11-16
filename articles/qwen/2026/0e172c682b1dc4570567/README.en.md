# Qwen-VLA: From Understanding the World to Acting in It

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-29

Qwen-VLA is a general Vision-Language-Action model built on the Qwen multimodal backbone, using an action decoder to produce continuous actions that unify robot manipulation, vision-language navigation, and cross-embodiment control. Training proceeds in four stages: text-to-action pretraining without images (T2A), multimodal joint continued pretraining, SFT with separate multi-task and real-robot branches, and closed-loop RL with PPO in SimplerEnv, yielding Qwen-VLA-Base and Qwen-VLA-Instruct. The blog reports 97.9% on LIBERO, 73.7% on Simpler-WidowX, 86.1%/87.2% on RoboTwin-Easy/Hard, 57.5% success on VLN-CE R2R Val-Unseen, and 83.6%/76.9% in-domain/OOD success for the pretrained model in real ALOHA dual-arm experiments.

## Practical use

Useful for understanding the data composition of a general VLA policy model (over 10,000 hours of public manipulation trajectories, 829 hours of EgoDex, about 7.2 million text-to-action synthetic trajectories) and the four-stage training recipe, plus quantitative comparisons of general versus specialized models across manipulation and navigation benchmarks, informing embodied intelligence model design.

## Evidence and limitations

The manipulation benchmark results come from simulation, and RL was performed only in SimplerEnv; the real-robot ALOHA and DOMINO (26.6% success rate) experiments are officially reported with limited scale and scenarios. The blog acknowledges that dynamic tasks, long-horizon tasks, and failure recovery remain challenges, and real deployment effectiveness requires independent verification.

[Source](https://qwen.ai/blog?id=qwenvla)
