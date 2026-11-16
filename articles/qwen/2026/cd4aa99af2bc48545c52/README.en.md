# Qwen-Robot Suite: A Foundation Model Suite for Physical World Intelligence

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-16

The blog introduces Qwen-Robot Suite, comprising three foundation models: Qwen-RobotNav unifies five navigation task families (trained on 15.6 million samples), Qwen-RobotManip achieves cross-embodiment training via a unified 80-dimensional state-action representation and camera-frame delta pose on over 38,100 hours of open-source data, and Qwen-RobotWorld trains world models for over 20 embodiments on an 8.6 million video-text pair corpus using a natural-language action interface. The three models are exposed via language-first interfaces to upper-level Qwen agents (e.g., a Qwen3.5 planner that decomposes subtasks). The blog reports results including 91.4% on LIBERO-Plus, first place on RoboChallenge Table30 general track (45% SR), and first place on EWMBench.

## Practical use

Readers can quickly understand each of the three models' positioning, key designs (controllable observation protocol, unified action space, language action interface), and the architecture for combining them into an agent system, helping decide which technical blog to read in depth or whether to try the Chat2Robot demo.

## Evidence and limitations

All performance figures are officially self-reported benchmark evaluations or real-robot demo results; wet-lab and real-machine performance come from official reports. Chat2Robot supports only Qwen-RobotManip and was trained solely on RoboTwin-Clean data containing 50 tasks, which the blog explicitly states is not a polished policy; technical details on the navigation agent system and EQA improvements will be published in later updates.

[Source](https://qwen.ai/blog?id=qwen-robotsuite)
