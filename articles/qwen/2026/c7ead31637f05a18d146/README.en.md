# Qwen-RobotNav: A Scalable Navigation Model Designed for an Agentic Navigation System

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-16

Qwen-RobotNav is a Qwen3-VL-based navigation model whose context strategy is configurable at inference time via a task mode and four observation control axes: visual token budget, temporal decay, camera weights, and frame sampling mode. It was trained on 15.6 million samples with randomization of all parameters during training, and a single set of weights reports leading results across five task families, e.g., 8B model at 72.1% SR on VLN-CE R2R and 76.5% SR on RxR, plus HM3Dv2 object navigation, EVT-Bench tracking, NAVSIM driving, and EQA. In a two-level system it serves as a reconfigurable navigation primitive: a higher-level planner issues subgoals and invocation parameters in natural language, with two-level memory maintained via trajectory summaries and an evidence notebook; it was deployed on a Unitree Go2 quadruped (Jetson Thor, 196ms latency) performing zero-shot instruction navigation and open-ended tasks in unseen environments.

## Practical use

Useful for understanding context modeling for multi-task navigation, the architecture treating a navigation model as an agent-callable primitive, and randomizing configurations at training time to generalize at inference time; the benchmark tables serve as a comparison reference for VLN, object navigation, tracking, driving, and EQA methods.

## Evidence and limitations

All performance numbers are officially reported benchmark results; real-robot demos cover only a few scenes on one quadruped in zero-shot unseen settings, not other platforms or broad real-world conditions. EQA results depend on a specific higher-level model pairing, and the two-level memory and automated video synthesis data pipeline lack independent ablation details.

[Source](https://qwen.ai/blog?id=qwen-robotnav)
