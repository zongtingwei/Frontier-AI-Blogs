---
article_id: 0e172c682b1dc4570567
source_content_hash: ca72021521ad36d46f0499ea0783726890cacd976abdff4d3c6c786a89c9eaf5
source_summary_hash: 71d2ac6bd798d670d056f462b6a2d74ea6dbdae438fda18f8283c6dacc023a22
generated_at: '2026-11-16T08:45:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The full training pipeline progresses through four stages, from language
  priors to closed-loop control.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:48+00:00'
  input_hash: 9a84114e7808721e9a7304a40c6f79731534ee74d2ff85384013b8e3f571beaa
---

# Qwen-VLA: From Understanding the World to Acting in It

Qwen-VLA is a general Vision-Language-Action model built on the Qwen multimodal backbone, using an action decoder to produce continuous actions that unify robot manipulation, vision-language navigation, and cross-embodiment control. Training proceeds in four stages: text-to-action pretraining without images (T2A), multimodal joint continued pretraining, SFT with separate multi-task and real-robot branches, and closed-loop RL with PPO in SimplerEnv, yielding Qwen-VLA-Base and Qwen-VLA-Instruct. The blog reports 97.9% on LIBERO, 73.7% on Simpler-WidowX, 86.1%/87.2% on RoboTwin-Easy/Hard, 57.5% success on VLN-CE R2R Val-Unseen, and 83.6%/76.9% in-domain/OOD success for the pretrained model in real ALOHA dual-arm experiments.

## Practical use

Useful for understanding the data composition of a general VLA policy model (over 10,000 hours of public manipulation trajectories, 829 hours of EgoDex, about 7.2 million text-to-action synthetic trajectories) and the four-stage training recipe, plus quantitative comparisons of general versus specialized models across manipulation and navigation benchmarks, informing embodied intelligence model design.

## Evidence and limitations

The manipulation benchmark results come from simulation, and RL was performed only in SimplerEnv; the real-robot ALOHA and DOMINO (26.6% success rate) experiments are officially reported with limited scale and scenarios. The blog acknowledges that dynamic tasks, long-horizon tasks, and failure recovery remain challenges, and real deployment effectiveness requires independent verification.

[Source](https://qwen.ai/blog?id=qwenvla)
