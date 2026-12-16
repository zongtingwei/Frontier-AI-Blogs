---
article_id: c3b6e210e9fc47330a5d
source_content_hash: 7ca3f84acc8e34573bb853d51be2b66ce9dd5e738e392371bb3cab4bf2b8a40e
source_summary_hash: 023203803e773da4cd09725d1a29c160bc441e0f21a19b7468942668444ca0c7
generated_at: '2026-12-16T04:07:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We train the GR-3 model on a mixture of data sources, including robot
  trajectory data for imitation learning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:50+00:00'
  input_hash: 780264d2f5161ff1e3c6bc9cb154cf22a0a16a4edff494aa89d15b20dddbec6f
---

# GR-3 Technical Report: A Vision-Language-Action Model for Bimanual Mobile Robots

ByteDance Seed's GR-3 is a 4B-parameter vision-language-action (VLA) model using a mixture-of-transformers architecture built on Qwen2.5-VL-3B-Instruct, with an action DiT that predicts action chunks via flow matching. Training combines robot trajectory imitation learning (with task-state auxiliary supervision forcing the action module to attend to language instructions), co-training with web-scale vision-language data, and fine-tuning on a small number of human trajectories collected via VR devices (~450 trajectories/hour vs ~250/hour for teleoperation). It runs on the 22-DoF bimanual mobile robot ByteMini with QDD joint actuators and spherical wrist design. In real-world experiments across three tasks, GR-3 achieved 77.1% and 57.8% success on unseen instructions and unseen objects in generalizable pick-and-place (vs 40% for baseline π0); with only 10 human trajectories per object, unseen-object success rose from 57.8% to 86.7%; the long-horizon table-bussing task reached 97.5% in the IF setting (π0: 53.8%); and clothes hanging averaged 86.7%, 83.9%, and 75.8% task progress in Basic, Position, and unseen-clothes settings. Ablations show RMSNorm in the DiT and task-state supervision contribute significantly to instruction-following ability.

## Practical use

Useful for understanding VLA architecture details (KV cache reuse, AdaLN timestep injection, RMSNorm for training stability), multi-source co-training recipes, invalid-instruction rejection mechanisms, and data collection efficiency comparisons between VR-captured human trajectories and teleoperation for few-shot cross-embodiment transfer—valuable for both robot policy learning research and engineering practice.

## Evidence and limitations

All results are self-reported real-robot experiments evaluated on specific tasks and object sets, with environment layouts controlled via pre-captured masks for comparability. GR-3 still errs on unseen instructions involving entirely new concepts, struggles to grasp unseen-shaped objects, and as an imitation learning method can get stuck in out-of-distribution states and fail to recover from failures. The report is dated September 23, 2025, and π0 comparisons use its official open-source implementation fine-tuned per task.

[Source](https://arxiv.org/pdf/2507.15493)
