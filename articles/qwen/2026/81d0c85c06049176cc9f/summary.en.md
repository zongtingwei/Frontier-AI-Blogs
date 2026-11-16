---
article_id: 81d0c85c06049176cc9f
source_content_hash: ed3b2d59612c197463c4ccb1db608895b789b0b77c605e223fab70944ee9bba7
source_summary_hash: 58004febf73745a4792fb888e51ff3c8fb059180ded9da30df423aaa2adc3ba8
generated_at: '2026-11-16T15:49:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: ranks 1st overall on EWM- Bench and DreamGen Bench, outperforms all
  open-source models on WorldModelBench
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: b3ed1d00f494b05c75fde5cb58e6cf93186a8bc558f6418915b2a7cea2b30327
---

# Qwen-RobotWorld Technical Report: Unifying Embodied World Modeling through Language-Conditioned Video Generation

The Qwen Team's technical report introduces Qwen-RobotWorld, a language-conditioned video world model that uses natural language as a unified action interface across four embodied domains: robot manipulation, autonomous driving, indoor navigation, and human-to-robot transfer. The architecture uses a 60-layer two-stream MMDiT (20B) that fuses frozen Qwen2.5-VL (7B) semantic encoding with Wan-VAE video latents via layer-wise joint attention, plus asymmetric 3D RoPE (16/56/56 dims) and a three-stage Scene2Robot conditioning mechanism for cross-embodiment video editing. Training data is the EWK corpus of ~8.6M video-text pairs and over 200M frames, standardizing 20+ robot embodiments and 500+ action types into a language interface, with ~5.9M manipulation samples (~1.6M multi-view), ~200K driving samples (~2405 hours from Waymo, NVIDIA PhysicalAI-AD, Bench2Drive, Sekai), and 6064 VLNVerse navigation trajectories; training uses a generalist-plus-expert two-stage curriculum with flow matching and Megatron-LM hybrid parallelism. The report claims first place on EWMBench overall (4.60, HSD 0.566, 33% above second place), DreamGen Bench (4.952), and best open-source results on WorldModelBench (8.99) and PBench (0.804), with zero-shot generalization and multi-view consistency shown on RoboTwin-IF.

## Practical use

The report explains how to unify heterogeneous embodied action representations via a language action interface, how to build large-scale cross-embodiment video-text corpora (with a reusable five-tier hierarchical annotation and quality filtering pipeline), and gives implementation details of the two-stream MMDiT, 3D RoPE, and multi-view stitching training. Three proposed application directions (synthetic data for policy training, virtual environments for policy evaluation, language-guided planning) can serve as a reference framework for deploying embodied world models.

## Evidence and limitations

All performance numbers are self-reported benchmark results by the report's authors; some instruction-following scores use Qwen2.5-VL itself as the evaluator, creating evaluator correlation, and common-sense/visual-quality deficits on WorldModelBench and PBench are attributed to lower output resolution. Video quality and multi-view consistency are shown only as qualitative cases, with no downstream real-robot policy training or closed-loop control experiments; model weights and the EWK dataset are not stated to be released, and some benchmarks are small (EWMBench has only 21 samples).

[Source](https://qianwen-res.oss-accelerate.aliyuncs.com/qwenrobot/papers/Qwen_RobotWorld.pdf)
