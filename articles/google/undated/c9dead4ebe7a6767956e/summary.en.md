---
article_id: c9dead4ebe7a6767956e
source_content_hash: e545012ae3494b8410b969a7b93d4b9aaacef64614e0964b57d47f923a9000eb
source_summary_hash: 340dfddd9cc93a08e26dc6dddf53554b6650ee5ad76e9a0afe4a05884dd7b5ec
generated_at: '2026-11-16T15:51:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini Robotics On-Device is a state-of-the-art Vision-Language-Action
  (VLA) model based on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:43+00:00'
  input_hash: e71b1f35ed9109578697a534dd78830a6d70ab743b37e290cccf4d238986ce71
---

# Gemini Robotics On-Device 2 Model Card

The model card introduces Gemini Robotics On-Device 2, a vision-language-action (VLA) model for general robot manipulation built on a Gemma-based on-device model and Gemini Robotics 1.5 technology, enabling efficient local inference. It takes text, images, and robot proprioceptive numeric inputs and outputs robot action values; training data of images, text, and robot sensor/action data was deduplicated, safety-filtered, and quality-filtered, trained with TPUs, JAX, and ML Pathways, and distributed only to Trusted Testers. Evaluation covered simulation and real-robot benchmarks for scene, instruction, action generalization, and out-of-distribution instruction following, reporting significant gains over On-Device 1 across robot embodiments, faster learning and higher final success rates on platforms introduced only in post-training, near-parity with larger models like Gemini Robotics VLA on in-domain tasks, suitability for dual-arm robots, with known limits on out-of-distribution generalization and control of high-degree-of-freedom robots.

## Practical use

Helps robot developers and testers understand the on-device VLA model's architecture, input/output formats, training and evaluation setup, applicable scenarios (dual-arm stationary manipulation), and known limitations, to assess local deployment and design layered safety schemes (semantic safety, low-level controllers, and hardware safety mechanisms).

## Evidence and limitations

The card only briefly describes evaluation methods, and data-scaling comparisons are shown as charts without concrete numbers; results mainly come from stationary dual-arm manipulation tasks, with mobile platforms and whole-body control risks outside the current evaluation scope. The model is available only to Trusted Testers, and safety metrics such as collision rate and motion quality are listed without specific data.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-On-Device-2-Model-Card.pdf)
