# Gemini Robotics On-Device 2 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d7fe703c0fba456137c7e9cd7c22c997c78e67a24be6a44ed1078b25a492a568.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 30 July 2026

The model card introduces Gemini Robotics On-Device 2, a vision-language-action (VLA) model for general robot manipulation built on a Gemma-based on-device model and Gemini Robotics 1.5 technology, enabling efficient local inference. It takes text, images, and robot proprioceptive numeric inputs and outputs robot action values; training data of images, text, and robot sensor/action data was deduplicated, safety-filtered, and quality-filtered, trained with TPUs, JAX, and ML Pathways, and distributed only to Trusted Testers. Evaluation covered simulation and real-robot benchmarks for scene, instruction, action generalization, and out-of-distribution instruction following, reporting significant gains over On-Device 1 across robot embodiments, faster learning and higher final success rates on platforms introduced only in post-training, near-parity with larger models like Gemini Robotics VLA on in-domain tasks, suitability for dual-arm robots, with known limits on out-of-distribution generalization and control of high-degree-of-freedom robots.

## Practical use

Helps robot developers and testers understand the on-device VLA model's architecture, input/output formats, training and evaluation setup, applicable scenarios (dual-arm stationary manipulation), and known limitations, to assess local deployment and design layered safety schemes (semantic safety, low-level controllers, and hardware safety mechanisms).

## Evidence and limitations

The card only briefly describes evaluation methods, and data-scaling comparisons are shown as charts without concrete numbers; results mainly come from stationary dual-arm manipulation tasks, with mobile platforms and whole-body control risks outside the current evaluation scope. The model is available only to Trusted Testers, and safety metrics such as collision rate and motion quality are listed without specific data.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-On-Device-2-Model-Card.pdf)
