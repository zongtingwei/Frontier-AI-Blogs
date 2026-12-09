---
article_id: 85fe63d3f9a08f16bf46
source_content_hash: 6fa1934a7e98cdcd1ef9a24d78930500341954e77b7aff539ada29da69bc919e
source_summary_hash: 06232d0edc4c93b98bada2b804e2b8963e0eb1114e263e9a1a4f08a3525181d6
generated_at: '2026-11-16T15:51:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Gemini Robotics-ER (Embodied Reasoning) 1.6 is a Vision-Language-Model
  that enhances
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:43+00:00'
  input_hash: 30333e51ca1a8809cb7fefc8e28d6cf7867497d771d5a9a6c99e922a6aa06aa5
---

# Gemini Robotics-ER 1.6 Model Card

This report describes Gemini Robotics-ER (Embodied Reasoning) 1.6, a vision-language model based on Gemini 3.0 Flash for enhanced spatial and physical reasoning, released in April 2026. It accepts text, image, audio, and video input with a 128k-token context window and up to 64K tokens of text output, trained on Gemini 3.0's training data plus additional embodied-reasoning task datasets on Google TPUs using JAX and ML Pathways. The model targets key robot reasoning tasks—visual and spatial understanding, task planning, and success detection—and the report states it complies with Gemini safety policies on adversarial spatial reasoning tasks, shows notable improvement over the predecessor in respecting physical safety constraints, and was tested for identifying safety hazards in human-centered scenarios.

## Practical use

Developers can quickly learn the model's input/output specifications, context window, training hardware and software stack, intended uses (visual and spatial understanding, task planning, success detection), and the boundary that it is prohibited in safety-critical scenarios.

## Evidence and limitations

The model card gives no evaluation numbers directly; benchmark procedures and results are only referenced via Figures 1–3 in the launch post, and training data details and known limitations defer to the Gemini 3.0 Flash model card. The model is explicitly barred from safety-critical uses like medical or transportation applications, and the ethics risk assessment reuses the Gemini ER 1.5 report—official self-reporting without independent verification.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-ER-1-6-Model-Card.pdf)
