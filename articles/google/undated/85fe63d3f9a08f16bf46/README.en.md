# Gemini Robotics-ER 1.6 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/a8e5bd114c0fee3cd25d518a3168579c9e649a39b4f8fe348fb01e82abc29b43.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 20 April 2026

This report describes Gemini Robotics-ER (Embodied Reasoning) 1.6, a vision-language model based on Gemini 3.0 Flash for enhanced spatial and physical reasoning, released in April 2026. It accepts text, image, audio, and video input with a 128k-token context window and up to 64K tokens of text output, trained on Gemini 3.0's training data plus additional embodied-reasoning task datasets on Google TPUs using JAX and ML Pathways. The model targets key robot reasoning tasks—visual and spatial understanding, task planning, and success detection—and the report states it complies with Gemini safety policies on adversarial spatial reasoning tasks, shows notable improvement over the predecessor in respecting physical safety constraints, and was tested for identifying safety hazards in human-centered scenarios.

## Practical use

Developers can quickly learn the model's input/output specifications, context window, training hardware and software stack, intended uses (visual and spatial understanding, task planning, success detection), and the boundary that it is prohibited in safety-critical scenarios.

## Evidence and limitations

The model card gives no evaluation numbers directly; benchmark procedures and results are only referenced via Figures 1–3 in the launch post, and training data details and known limitations defer to the Gemini 3.0 Flash model card. The model is explicitly barred from safety-critical uses like medical or transportation applications, and the ethics risk assessment reuses the Gemini ER 1.5 report—official self-reporting without independent verification.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-ER-1-6-Model-Card.pdf)
