# Qwen-RobotManip: Alignment Unlocks Scale for Robotic Manipulation Foundation Models

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-16

Qwen-RobotManip is a VLA foundation model built on Qwen-VL, using a unified 80-dim cross-embodiment state-action representation, camera-frame end-effector poses, and in-context policy adaptation. Using only open-source data, the team built ~38,100 hours of pretraining corpus and a human-to-robot synthesis pipeline converting ~1,933 hours of egocentric human video into ~24,808 hours of robot demonstrations across 15 embodiments. Officially reported results include 91.4% on LIBERO-Plus, 69.4% on RoboTwin-C2R Hard, 45.6% on EBench, outperforming baselines like π0.5, and a first-place 45% success rate on RoboChallenge Table30 v1 general track.

## Practical use

Offers a concrete technical recipe for cross-embodiment VLA models (unified representation, data synthesis, multi-stage data cleaning) plus quantified OOD benchmark comparisons in simulation and on real robots. It also argues that standard IID benchmarks cannot distinguish pretraining quality, which informs robot model evaluation design.

## Evidence and limitations

All results are Qwen team self-reported, with limited sample sizes in simulation and real-robot tests (5–10 trials per task). The blog acknowledges contact-rich long-horizon tasks, failure recovery, and continual learning remain challenging, and the data scaling law is validated only on specific benchmarks.

[Source](https://qwen.ai/blog?id=qwen-robotmanip)
