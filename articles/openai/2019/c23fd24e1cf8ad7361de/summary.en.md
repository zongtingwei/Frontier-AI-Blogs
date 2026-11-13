---
article_id: c23fd24e1cf8ad7361de
source_content_hash: 446dc6f6613ba02fe515d35a00df423cc1bf95fdb8ddc5febd6d8d8c3f8df383
source_summary_hash: 4b6ea666add84759af7096a66d5a4d8d0c409a6dfeac75b2e6126ce5991dbeae
generated_at: '2026-11-13T10:50:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We also provide a standardized method of comparing algorithms and how
  well they avoid costly mistakes while learning.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:07+00:00'
  input_hash: 8ecb407e39d7f55dccdec2dc4e993be9fb40c5ae6b72dd5c44f195be9a29e735
---

# Safety Gym

Safety Gym evaluates agents' ability to avoid dangerous behavior while learning, using cost functions and constraints separate from task rewards. The benchmark includes three robots, three task types, and two difficulty levels, comparing unconstrained RL, Lagrangian-penalty methods, and CPO; preliminary results show the hardest environments remain challenging for then-current methods, with Lagrangian methods outperforming CPO. Evaluation tracks task return, per-episode cost, and average cost across training.

## Practical use

Provides environments, algorithm baselines, and evaluation dimensions for safe-exploration experiments, especially for jointly reporting task gains and violation costs during training.

## Evidence and limitations

Safety here is defined mainly by simulation costs such as collisions and cannot be equated to real-system safety guarantees; the algorithm ranking is a preliminary result on this benchmark.

[Source](https://openai.com/index/safety-gym)
