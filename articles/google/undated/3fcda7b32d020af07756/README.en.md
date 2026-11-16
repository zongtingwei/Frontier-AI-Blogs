# Gemini Robotics On-Device Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c7289fa5d75d7665c2a7c981ca38393a7350390db65fa572157f0f65247e6207.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 1 July 2025

The report introduces Gemini Robotics On-Device, a vision-language-action (VLA) model built on Gemma for general robot manipulation that runs efficiently locally, supports multiple tasks, scenes, and robot types, and at the time was available to a limited set of trusted testers. Inputs are text, images, and robot proprioception values; outputs are robot action values. Built on Gemini Robotics technology and trained on Google TPUs with JAX and ML Pathways using deduplicated, safety- and quality-filtered image, text, and robot sensor/action data, it was evaluated with the Gemini Robotics Benchmark on scene, instruction, and action generalization and out-of-distribution instruction following, performing close to the flagship Gemini Robotics model while running entirely locally and outperforming the then-best on-device VLA model when fine-tuned with fewer than 100 samples on seven dexterous manipulation tasks of varying difficulty. The report also discusses safety risks including errors and misalignment, bias, and misuse, recommending a layered safety approach combining an Embodied Reasoning model with hardware-level low-level safety controllers, reviewed by an internal Responsibility and Safety Council (RSC).

## Practical use

Helps robot developers and safety reviewers understand the model's input/output interface, training and evaluation setup, performance comparison with the flagship model, fine-tuning sample requirements (under 100 examples), and its layered safety architecture.

## Evidence and limitations

Results are self-reported from Google DeepMind internal evaluations and benchmarks, and the model was available only to selected trusted testers at the time. The fine-tuning comparison covers seven tasks with fewer than 100 samples, so generalization to other tasks or hardware needs separate validation; the model card may be revised with version updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-On-Device-Model-Card.pdf)
