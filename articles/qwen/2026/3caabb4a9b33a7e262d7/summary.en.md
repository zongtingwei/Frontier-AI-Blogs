---
article_id: 3caabb4a9b33a7e262d7
source_content_hash: 7184f70e471bdd4f5185b8c39ddd0b772f841878fb475af4945aca8b86fbaaec
source_summary_hash: 5a852fc6a21b44f27c101d9604ba644dba21aaa34a7acd275da07ebf19681c54
generated_at: '2026-11-16T08:45:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Qwen-RobotManip is a generalizable Vision-Language-Action (VLA) foundation
  model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:51+00:00'
  input_hash: 2fe67e5a5ec883cb21b1885dc87ed5c584aeaf2101ff92e3e5b831f94753af11
---

# Qwen-RobotManip: Alignment Unlocks Scale for Robotic Manipulation Foundation Models

Qwen-RobotManip is a VLA foundation model built on Qwen-VL, using a unified 80-dim cross-embodiment state-action representation, camera-frame end-effector poses, and in-context policy adaptation. Using only open-source data, the team built ~38,100 hours of pretraining corpus and a human-to-robot synthesis pipeline converting ~1,933 hours of egocentric human video into ~24,808 hours of robot demonstrations across 15 embodiments. Officially reported results include 91.4% on LIBERO-Plus, 69.4% on RoboTwin-C2R Hard, 45.6% on EBench, outperforming baselines like π0.5, and a first-place 45% success rate on RoboChallenge Table30 v1 general track.

## Practical use

Offers a concrete technical recipe for cross-embodiment VLA models (unified representation, data synthesis, multi-stage data cleaning) plus quantified OOD benchmark comparisons in simulation and on real robots. It also argues that standard IID benchmarks cannot distinguish pretraining quality, which informs robot model evaluation design.

## Evidence and limitations

All results are Qwen team self-reported, with limited sample sizes in simulation and real-robot tests (5–10 trials per task). The blog acknowledges contact-rich long-horizon tasks, failure recovery, and continual learning remain challenging, and the data scaling law is validated only on specific benchmarks.

[Source](https://qwen.ai/blog?id=qwen-robotmanip)
