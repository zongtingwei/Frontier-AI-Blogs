---
article_id: 3fcda7b32d020af07756
source_content_hash: 929f29aa53d9465e3b99090f86c49f1b83250eba7bd5c007487c62803a8a679b
source_summary_hash: a245ce0e05e51c5f8d113dd167ab9ae5383239bafb7f577188f5d187cdab9bb0
generated_at: '2026-11-16T15:52:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: performed similarly with our flagship Gemini Robotics model on both
  generalization and instruction following performance while running entirely locally
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:43+00:00'
  input_hash: 9e1c77580832f83a0e90d75297a9c2a49f1f5ccd74d654a06119087eaba31cbf
---

# Gemini Robotics On-Device Model Card

The report introduces Gemini Robotics On-Device, a vision-language-action (VLA) model built on Gemma for general robot manipulation that runs efficiently locally, supports multiple tasks, scenes, and robot types, and at the time was available to a limited set of trusted testers. Inputs are text, images, and robot proprioception values; outputs are robot action values. Built on Gemini Robotics technology and trained on Google TPUs with JAX and ML Pathways using deduplicated, safety- and quality-filtered image, text, and robot sensor/action data, it was evaluated with the Gemini Robotics Benchmark on scene, instruction, and action generalization and out-of-distribution instruction following, performing close to the flagship Gemini Robotics model while running entirely locally and outperforming the then-best on-device VLA model when fine-tuned with fewer than 100 samples on seven dexterous manipulation tasks of varying difficulty. The report also discusses safety risks including errors and misalignment, bias, and misuse, recommending a layered safety approach combining an Embodied Reasoning model with hardware-level low-level safety controllers, reviewed by an internal Responsibility and Safety Council (RSC).

## Practical use

Helps robot developers and safety reviewers understand the model's input/output interface, training and evaluation setup, performance comparison with the flagship model, fine-tuning sample requirements (under 100 examples), and its layered safety architecture.

## Evidence and limitations

Results are self-reported from Google DeepMind internal evaluations and benchmarks, and the model was available only to selected trusted testers at the time. The fine-tuning comparison covers seven tasks with fewer than 100 samples, so generalization to other tasks or hardware needs separate validation; the model card may be revised with version updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-On-Device-Model-Card.pdf)
