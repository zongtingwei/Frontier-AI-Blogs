---
article_id: c7ead31637f05a18d146
source_content_hash: 8bf0294008c87867a45b47177726a2d295ba2a70644c2d6307a2c9bd275e0dae
source_summary_hash: c59e67ffb19fa4ee6db89b4f3ba54acf8698e6df9bc1256ec4ec2d0a0b2953bb
generated_at: '2026-11-16T08:45:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: trained on **15.6 million samples** with training-time randomization
  over all parameters
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:48+00:00'
  input_hash: 27d1a77f0cf53ed6a3e689ee563498ab7626d21a2f1233b44ce5ee091af06067
---

# Qwen-RobotNav: A Scalable Navigation Model Designed for an Agentic Navigation System

Qwen-RobotNav is a Qwen3-VL-based navigation model whose context strategy is configurable at inference time via a task mode and four observation control axes: visual token budget, temporal decay, camera weights, and frame sampling mode. It was trained on 15.6 million samples with randomization of all parameters during training, and a single set of weights reports leading results across five task families, e.g., 8B model at 72.1% SR on VLN-CE R2R and 76.5% SR on RxR, plus HM3Dv2 object navigation, EVT-Bench tracking, NAVSIM driving, and EQA. In a two-level system it serves as a reconfigurable navigation primitive: a higher-level planner issues subgoals and invocation parameters in natural language, with two-level memory maintained via trajectory summaries and an evidence notebook; it was deployed on a Unitree Go2 quadruped (Jetson Thor, 196ms latency) performing zero-shot instruction navigation and open-ended tasks in unseen environments.

## Practical use

Useful for understanding context modeling for multi-task navigation, the architecture treating a navigation model as an agent-callable primitive, and randomizing configurations at training time to generalize at inference time; the benchmark tables serve as a comparison reference for VLN, object navigation, tracking, driving, and EQA methods.

## Evidence and limitations

All performance numbers are officially reported benchmark results; real-robot demos cover only a few scenes on one quadruped in zero-shot unseen settings, not other platforms or broad real-world conditions. EQA results depend on a specific higher-level model pairing, and the two-level memory and automated video synthesis data pipeline lack independent ablation details.

[Source](https://qwen.ai/blog?id=qwen-robotnav)
