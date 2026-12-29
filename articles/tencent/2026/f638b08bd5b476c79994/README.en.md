# Hypa: Scaling Agents to the Physical World

[Tencent Hunyuan blogs](../../../../indexes/en/tencent/README.md) · [Browse by year](../../../../indexes/en/tencent/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-28

Tencent Hunyuan's blog introduces Hypa (Hunyuan Physical Agent), a framework arguing that robot-using agents (RUAs) can be built directly on coding agents like Claude Code and Codex, connecting to the physical world through five tool interfaces (/spec, /status, /observe, /act, /finish) with no privileged simulation information. The team also built the AutoRoboTask pipeline to synthesize simulation environments and trajectories, and post-trained Hy4 Base with 100,000 RUA trajectories to produce Hy4-Hypa. On the RoboDojo and RoboTwin 2.0 benchmarks, average success rate rose from 34.0% to 64.7% while average per-task cost fell from $1.28 to $0.52; ablations show camera calibration information matters more than depth maps or extra geometry tools.

## Practical use

Useful for understanding how to reuse coding agents for robot manipulation with a minimal tool interface, the pipeline design for automatically synthesizing simulation environments and training trajectories with verifiable outcomes, and—via the ablations—which interface information to prioritize when building RUA systems.

## Evidence and limitations

Results come mainly from simulation benchmarks (RoboDojo, RoboTwin 2.0 C2R, RoboCasa365), and the blog itself states the system has not yet been evaluated on real robots. Performance and cost figures are officially self-reported, tests imposed fixed limits on rounds, time, and image counts, and cross-robot transfer experiments used training data restricted to fixed-base dual-arm tabletop tasks.

[Source](https://hunyuan.tencent.com/hypa)
