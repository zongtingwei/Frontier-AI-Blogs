---
article_id: 59d2e8ab0c56735324db
source_content_hash: 573342eacc08e8dbb8405f693ed6a656c047c395cade5bb90f61a546408a4b0b
source_summary_hash: 89382d9558b949556696d7f55909aee78331549f2fadd3fc56c5fabcd2b233ca
generated_at: '2026-11-16T15:50:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we express the actions as text tokens and incorporate them
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:52+00:00'
  input_hash: 4c8e2f542d847111b58ce7dffcb34bc64d9b64d55269d48a6822fdda8a6efd45
---

# RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control

The RT-2 technical report introduces a vision-language-action (VLA) model that discretizes robot actions into 256 bins and encodes them as text tokens, folding them into a unified next-token-prediction objective alongside images and instructions so a pretrained VLM can directly output low-level control actions. Built on PaLI-X (5B/55B) and PaLM-E (12B) backbones, it is co-fine-tuned on web VQA data filtered from ~10B image-text pairs plus office-kitchen demonstrations collected over 17 months on 13 robots, with robot data about 50% (PaLI-X) or 66% (PaLM-E) of the training mix. Across ~6000 real-robot evaluations, RT-2 matches RT-1 on seen tasks but averages ~2x the generalization of RT-1 and MOO (6x other baselines) on unseen objects, backgrounds, and environments; on emergent capabilities (symbolic understanding, reasoning including math and multilingual tasks, person recognition), the best RT-2-PaLI-X-55B achieves 60% average success, over 3x RT-1. Ablations show co-fine-tuning beats robot-only fine-tuning, training a 5B model from scratch nearly fails, and scaling helps; with chain-of-thought augmentation (outputting a natural-language Plan before the action), the model performs multi-stage semantic reasoning such as improvised tool use (using a rock as a hammer).

## Practical use

Offers a concrete, reusable recipe for transferring web-scale VLM pretraining to low-level closed-loop robot control: the action tokenization scheme (integer tokens for PaLI-X, 256 low-frequency tokens for PaLM-E), co-fine-tuning data ratios, output vocabulary constraints, multi-TPU cloud deployment for 1-3 Hz (55B) or ~5 Hz (5B) inference, plus a generalization evaluation taxonomy (unseen objects/backgrounds/environments and emergent capabilities).

## Evidence and limitations

Physical skills remain confined to the skill distribution seen in the robot data—the model cannot learn new actions (e.g., wiping with a towel, tool use) and struggles with part-specific grasping, dexterous fine motion, and multi-layer indirect reasoning; the 55B model runs at only 1-3 Hz, so compute cost may bottleneck high-frequency control, and few suitable VLMs exist. All results are Google DeepMind's self-reported evaluations on its own robot and web data, Language-Table results are simulated, emergent-capability samples are small (~5 trials per instruction), and findings may not transfer to other robot platforms or settings.

[Source](https://robotics-transformer2.github.io/assets/rt2.pdf)
