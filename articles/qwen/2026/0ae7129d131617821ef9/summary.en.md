---
article_id: 0ae7129d131617821ef9
source_content_hash: 6f317bd9ff07101c1c95ce83931c9ce1aad6fe578a187232af651c7227ab5932
source_summary_hash: 31b6631c4d79fc258401f313bec73ac892cf934b81fdc4eed2704a3620c0165f
generated_at: '2026-12-16T16:48:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reframes the central challenge of multi-task navigation as observation
  context modelling rather than
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T16:49:36+00:00'
  input_hash: 5db918ffb130aa0607eed7784e9c431e0deb8f0723c6391cbd522e21b63c306e
---

# Qwen-RobotNav Technical Report: A Scalable Navigation Model Designed for an Agentic Navigation System

Qwen-RobotNav is a scalable navigation model built on Qwen3-VL that frames multi-task navigation as observation context modelling rather than architecture design. It exposes task modes (VLN, PointNav, ObjNav, Tracking) and configurable observation parameters (visual token budget B 2048–4096, temporal decay γ, camera weights) via a parameterized interface, allocating tokens across cameras and timesteps by weight; training randomizes all parameters so an external planner can reconfigure the model at inference without changing the backbone. Trained on 15.6M samples (85% navigation trajectories across five task families including ~3.2M driving instances from nuScenes/OpenScene and 40K samples from a T2V generation pipeline, plus 15% vision-language reasoning data), the 8B model took 2,816 H100 GPU-hours and shows positive scaling from 2B to 8B; reported results include 76.5% SR on VLN-CE RxR Val-Unseen panoramic, 90.0% TR on EVT-Bench single-target tracking, 91.4 PDMS on NAVSIM (4B, with history prior; 79.5 without), a two-tier agent system reaching 76.7 SR on HM-EQA and 79.27 LLM Score on EXPRESS-Bench, and zero-shot real quadruped navigation of 21.78 m.

## Practical use

Readers learn the engineering recipe for a unified navigation foundation model: inference-time reconfigurable observation token allocation, training-time randomization for zero-shot configuration switching, an 85/15 trajectory–VLM co-training strategy (co-training prevents degradation into a reactive action mapper), and a system design treating the navigation model as a tool callable by a higher-level agent. Reported numbers enable comparison with baselines like NavFoM, ABot-N0, and TrackVLA++, and ablations quantify the effect of token budget and γ on SR/SPL/nDTW.

## Evidence and limitations

All results are self-reported simulation benchmarks and vendor deployment tests: NAVSIM depends on a real historical ego-state prior (flagged with ‡); AlpaSim zero-shot closed-loop driving trails specialized models (8B score only 0.17, 22.0% 8B/4B close-encounter rate); real-robot validation is a small set of demonstration cases, not statistical evaluation; on EVT-Bench SR (77.4/78.6) trails ABot-N0 and TrackVLA++, with only TR leading; and the token allocation algorithm is described by the authors as an empirical heuristic. Dated June 2026, this is an official technical report whose data and deployment claims should be taken at face value.

[Source](https://qianwen-res.oss-accelerate.aliyuncs.com/qwenrobot/papers/Qwen_RobotNav.pdf)
