---
article_id: a9b0164f5709f7e7a846
source_content_hash: 0af8524da2f96c7886c9d370aa95412554c9d1de63a377a32fc719923c78653f
source_summary_hash: 694a4ad7a1ec9079152de701cc31b796d80a024db5f8a8196f7ad816b8ea2774
generated_at: '2026-12-11T03:20:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: matches fixed-period polling at 95% success while cutting the Cognition-Sys2
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:18+00:00'
  input_hash: 6201b9660dfc8bcbe91eb1bcd5540eb3573aaa8149354a6ebd0935f8e8a633e7
---

# Hy-Embodied-Apexio-1.0: Always-On Perceptual Embodied X-agent for Interactive Operations

This technical report from Tencent Robotics X and the Hy team presents Hy-Embodied-Apexio-1.0, a hierarchical embodied architecture. An on-demand cognition layer pairs Cognition-Sys2 (slow deliberate planning) with Cognition-Sys1, which aligns subgoals with the current scene into goal tokens cached outside the control loop; an always-on PerAction core (≥15 Hz) unifies goal-blind perception, goal-conditioned action and progress estimation, and action-conditioned, goal-isolated consequence-prediction experts in a single latent Mixture-of-Transformers backbone, waking cognition only on prediction deviation or subgoal completion. The model family is pretrained on roughly 30.6k effective hours of cross-embodiment robot and human data. In continuous real tea-room tasks, event-driven wake-ups reduced Cognition-Sys2 input tokens by 74% at 95% success rate, with only 5% idle false wake-ups in empty scenes and action latency of 7.8–28.1 ms. On RoboTwin 2.0 the flagship m-size model with generative Cognition-Sys2 reached 79.4% average success, and 83.3% success in real-robot manipulation, 16.6 percentage points above π0.5. Reported limitations include weak navigation subtasks (42.5% average), no implemented reflex execution layer, no tactile/force sensing in pretraining, and continuous manipulation evaluation limited to a single tea-room scene.

## Practical use

Provides a complete design and training recipe, ablations, and real-robot evaluation for a hierarchical embodied system (fast-slow cognition decoupling, cached goal tokens, goal-isolated consequence prediction, event-driven wake-up), usable as a reference for designing continuous autonomous robot architectures, choosing cross-layer interfaces, and reasoning about latency-cost tradeoffs.

## Evidence and limitations

Evaluation is company/authors' reported results: continuous manipulation was tested in only one real tea-room scene with 20 standard trials and 3 thirty-minute sessions; baselines used different underlying executors and anomalies occurred naturally rather than being controlled injections; RoboTwin 2.0 is a simulation benchmark; navigation subtasks tested independently are weak. Most general conclusions depend on the specific 1.0 implementation, and some capabilities (reflex triggers, intrinsic goals, dialogue) are declared not yet implemented.

[Source](https://arxiv.org/pdf/2612.13810)
