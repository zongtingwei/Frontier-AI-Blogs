# Hy-Embodied-Apexio-1.0: Always-On Perceptual Embodied X-agent for Interactive Operations

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/aca6b78a046650738b8b9836b56db55d463c8a02ff400e74e09c0bf17357d851.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-08

This technical report from Tencent Robotics X and the Hy team presents Hy-Embodied-Apexio-1.0, a hierarchical embodied architecture. An on-demand cognition layer pairs Cognition-Sys2 (slow deliberate planning) with Cognition-Sys1, which aligns subgoals with the current scene into goal tokens cached outside the control loop; an always-on PerAction core (≥15 Hz) unifies goal-blind perception, goal-conditioned action and progress estimation, and action-conditioned, goal-isolated consequence-prediction experts in a single latent Mixture-of-Transformers backbone, waking cognition only on prediction deviation or subgoal completion. The model family is pretrained on roughly 30.6k effective hours of cross-embodiment robot and human data. In continuous real tea-room tasks, event-driven wake-ups reduced Cognition-Sys2 input tokens by 74% at 95% success rate, with only 5% idle false wake-ups in empty scenes and action latency of 7.8–28.1 ms. On RoboTwin 2.0 the flagship m-size model with generative Cognition-Sys2 reached 79.4% average success, and 83.3% success in real-robot manipulation, 16.6 percentage points above π0.5. Reported limitations include weak navigation subtasks (42.5% average), no implemented reflex execution layer, no tactile/force sensing in pretraining, and continuous manipulation evaluation limited to a single tea-room scene.

## Practical use

Provides a complete design and training recipe, ablations, and real-robot evaluation for a hierarchical embodied system (fast-slow cognition decoupling, cached goal tokens, goal-isolated consequence prediction, event-driven wake-up), usable as a reference for designing continuous autonomous robot architectures, choosing cross-layer interfaces, and reasoning about latency-cost tradeoffs.

## Evidence and limitations

Evaluation is company/authors' reported results: continuous manipulation was tested in only one real tea-room scene with 20 standard trials and 3 thirty-minute sessions; baselines used different underlying executors and anomalies occurred naturally rather than being controlled injections; RoboTwin 2.0 is a simulation benchmark; navigation subtasks tested independently are weak. Most general conclusions depend on the specific 1.0 implementation, and some capabilities (reflex triggers, intrinsic goals, dialogue) are declared not yet implemented.

[Source](https://arxiv.org/pdf/2612.13810)
