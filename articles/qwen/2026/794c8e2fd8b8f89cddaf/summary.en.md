---
article_id: 794c8e2fd8b8f89cddaf
source_content_hash: aed7cca027a566c852e5a0b6750b608995dbb8cd971c9359ddcbd74286f2842b
source_summary_hash: cdc63d8c492c570765ed82a506f60af75729182b8e1d0b387b9142d2818851a5
generated_at: '2026-11-16T15:49:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reaches 43.95 mAP and 60.99 map mIoU on nuScenes and 43.45 mAP and
  71.27 map mIoU on OpenScene
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 042742f3eb94d73777d28463f0c6f01260f5daf6fb4ceeab7116aa132463b731
---

# Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving

Qwen-Drive-1.0 is an autonomous driving VLM built on Qwen3.5-4B as a shared backbone, unifying 3D perception, driving VQA, and motion planning. An attached BEV head handles 3D detection, occupancy prediction, and BEV map segmentation, while a ~1.1B-parameter diffusion transformer Planning Expert (32 layers) caches the VLM's key/values and generates 5-second 50-waypoint trajectories via flow matching. Training spans four stages (perception-head pretraining, joint perception-VQA training, planning-expert pretraining, task-level-reward RL) with unified label spaces across nuScenes/OpenScene (7 detection, 10 occupancy, 6 map classes) and 5.53M driving VQA samples filtered to 3.09M. Results: nuScenes 43.95 mAP / 60.99 map mIoU; OpenScene 43.45 mAP / 71.27 map mIoU; driving VQA average 69.43 (+5.91 over Qwen3.5-4B); PAI-AV-CoC overall accuracy 41.26; WOD-E2E RFS 7.91; NAVSIM PDMS 90.7 after RL; AlpaSim closed-loop RL cut off-road rate from 24.0% to 12.0% with 11.0% at-fault near-miss rate. General VLM capability is largely retained (66.41 vs 67.40 average on knowledge benchmarks). The report also notes instability in multi-timescale causal attribution and reasoning-trajectory consistency, noisy machine-generated OpenScene occupancy labels, and a 26.6% drop in nuScenes occupancy mIoU from mixed training.

## Practical use

Offers concrete references for attaching explicit 3D perception and trajectory generation to a pretrained VLM without losing general ability: architecture (BEV probe, flow-matching planning head), four-stage training pipeline, cross-dataset label unification, and RL reward design. The reported negative results (occupancy label noise, cross-source negative transfer, reasoning-trajectory inconsistency) serve as warnings for similar work.

## Evidence and limitations

All results come from public benchmarks and simulators (nuScenes, OpenScene, NAVSIM, WOD-E2E, PAI-AV, AlpaSim) with no real-road deployment validation; WOD-E2E validation RFS 8.45 exceeding human 8.13 reflects in-training reward optimization rather than generalization, and NAVSIM is non-reactive pseudo-closed-loop so PDMS does not directly represent interactive driving quality. PAI-AV's standard set overlaps officially with training data (use its 700-frame leak-free subset, 3s average ADE 0.42 m); comparisons are vision-only, with no LiDAR baselines; PAI-AV-CoC is judged by Qwen-family models on self-built data, creating protocol correlation; and the report itself states planning reasoning remains unreliable in causal structure and trajectory consistency.

[Source](https://arxiv.org/pdf/2609.00111)
