# Genie 4 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d774538803d32931647bdeee3b70ddf755e649ad5df24864d4c0fb722d94dbbc.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 18 November 2026

The report describes Genie 4, a transformer-based multimodal world generation system built on Gemini Omni Flash, with Gemini handling reasoning and real-time steering. It takes text, images, and live user actions (e.g., keyboard and mouse) as input and outputs real-time 720p video at up to 24 frames per second with synchronized audio, including music, ambient sound, and interactively adjustable dialogue. Trained on video, audio, image, and text data with deduplication, safety, and quality filtering, it was evaluated with human and automated benchmarks against earlier world models such as Genie 3, with reported significant improvements in photorealism, motion smoothness, and real-time steering, and it is planned for distribution via Project Genie.

## Practical use

Readers can learn the system's input/output specifications, architectural dependencies, evaluation dimensions, known limitations, and content-safety mitigations, useful for assessing the application boundaries of real-time interactive world simulation in robot training environments, agent research, or interactive experience development.

## Evidence and limitations

The report calls the model a preview in an early-stage research area: visual details and object permanence drift over long sessions, and complex physical interactions, real-time audio accuracy, text rendering, spatial precision, and long-term consistency remain open problems. Results are developer self-reported comparisons without specific numbers, and frontier safety evaluations are inferred indirectly from Gemini 3.1 Pro and Gemini 3.7 Flash conclusions rather than from direct testing of Genie 4.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Genie-4-Model-Card.pdf)
