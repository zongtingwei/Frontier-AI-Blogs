---
article_id: 6eda7041091c3fd53265
source_content_hash: 318005edf39a6c2b0b85ee6efa7b2030bd245b66145fc8713b6fea8c86e45dd3
source_summary_hash: 5ebc638f43d850c40fdad14c90852b7bc8eb676613c7d5d721ac4322c76ee179
generated_at: '2026-11-16T15:50:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a visual goal-conditioned decision transformer capable of consuming
  action-
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:52+00:00'
  input_hash: 4c5fa3b836180f2f8d92d5cb179936691fadd12d2f0cbb42da0880df79b88af3
---

# RoboCat: A Self-Improving Generalist Agent for Robotic Manipulation

RoboCat is a 1.18B-parameter visual goal-conditioned transformer decision model based on the Gato architecture with a frozen pretrained VQ-GAN encoder, trained on 240 tasks and fine-tuned on 13 tasks across 2 simulated and 3 real robot embodiments (Sawyer, Panda, KUKA 14-DoF) using 36 real robots, with tasks including stacking, tower/pyramid building, grasping, and gear/fruit insertion or removal. Tasks are specified by goal images, and the model adapts to new tasks, objects, and embodiments with only 100–1000 demonstrations — e.g., real Panda fruit-in-bowl insertion success of about 84% after fine-tuning on 500 demonstrations, and KUKA large-gear grasping improving from 56% (500 demos) to 86% (1000 demos). The report shows a self-improvement loop in which fine-tuned agents autonomously generate data (with a reward model for success detection and policy-pool auto-reset) that, when added to the next training round, boosts overall performance and adaptation efficiency, with positive cross-task transfer; RoboCat clearly outperforms 59 single-task visual foundation model baselines on most training and few-shot fine-tuned tasks.

## Practical use

Provides a training recipe for multi-embodiment generalist robot policies, covering visual goal conditioning with hindsight goal relabeling, the role of VQ-GAN tokenization and future-image token prediction, few-shot fine-tuning workflows, and success detection plus policy-pool reset for autonomous data collection — useful for designing multi-task robot learning systems and low-demonstration pipelines for introducing new skills.

## Evidence and limitations

Experiments are limited to controlled lab settings with low background visual diversity; the model uses only behavior cloning without online reinforcement learning, and task success is largely counted by human visual inspection (the reward model's ~90% accuracy is used only for data collection and reset). Simulation and real settings are not systematically aligned, zero-shot performance on a new embodiment (KUKA) is 0% so fine-tuning is required, and the model is stated to be research-only and not deployed in production.

[Source](https://arxiv.org/pdf/2306.11706)
