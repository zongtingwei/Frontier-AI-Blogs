# Qwen-RobotWorld: Boundless Worlds for Embodied Agents

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-16

Qwen-RobotWorld uses natural language as a unified action interface, mapping manipulation, autonomous driving, and indoor navigation video data (8.6M video-text pairs covering 20+ robot embodiments and 500+ action types) into a single language-conditioned generation task. The model uses a dual-stream MMDiT diffusion architecture with a frozen Qwen2.5-VL as the action encoder, supports geometrically consistent multi-view generation from 2-4 cameras, and via a Scene2Robot mechanism retargets human demonstrations to 14 robot morphologies. Officially reported benchmark scores are 4.60 on EWMBench, 4.952 on DreamGen Bench, and a perfect physics score on WorldModelBench.

## Practical use

Shows how to unify heterogeneous action spaces (joint angles, steering commands, heading vectors) with language to enable cross-embodiment joint training, and describes a five-tier annotation pipeline plus staged general-to-specific training curriculum; benchmark tables allow comparison of video/world models on scene consistency and physical plausibility.

## Evidence and limitations

All performance figures are officially self-reported evaluations, measuring generated video quality rather than closed-loop success rates on real robots. The blog offers no validation of real-robot deployment or downstream VLA training outcomes, and the evaluation benchmarks were chosen by the team itself.

[Source](https://qwen.ai/blog?id=qwen-robotworld)
