---
article_id: f638b08bd5b476c79994
source_content_hash: 8aa0e0181aa0a8aac20dd912b6a94d830dc01aeeca1bfba798536c68db2a8e15
source_summary_hash: c0c9dea8e81dab2bd505104183f4c16e29ff57950295fcc61da625e2d89a365a
generated_at: '2026-12-29T00:39:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we post-trained Hy4 Base to produce Hy4-Hypa. Our results suggest that
  RUAs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-29T00:40:20+00:00'
  input_hash: b6d6301d8fa62ab4360284a904cc96223847cd29ab55848ca9d788427f25fd7c
---

# Hypa: Scaling Agents to the Physical World

Tencent Hunyuan's blog introduces Hypa (Hunyuan Physical Agent), a framework arguing that robot-using agents (RUAs) can be built directly on coding agents like Claude Code and Codex, connecting to the physical world through five tool interfaces (/spec, /status, /observe, /act, /finish) with no privileged simulation information. The team also built the AutoRoboTask pipeline to synthesize simulation environments and trajectories, and post-trained Hy4 Base with 100,000 RUA trajectories to produce Hy4-Hypa. On the RoboDojo and RoboTwin 2.0 benchmarks, average success rate rose from 34.0% to 64.7% while average per-task cost fell from $1.28 to $0.52; ablations show camera calibration information matters more than depth maps or extra geometry tools.

## Practical use

Useful for understanding how to reuse coding agents for robot manipulation with a minimal tool interface, the pipeline design for automatically synthesizing simulation environments and training trajectories with verifiable outcomes, and—via the ablations—which interface information to prioritize when building RUA systems.

## Evidence and limitations

Results come mainly from simulation benchmarks (RoboDojo, RoboTwin 2.0 C2R, RoboCasa365), and the blog itself states the system has not yet been evaluated on real robots. Performance and cost figures are officially self-reported, tests imposed fixed limits on rounds, time, and image counts, and cross-robot transfer experiments used training data restricted to fixed-base dual-arm tabletop tasks.

[Source](https://hunyuan.tencent.com/hypa)
