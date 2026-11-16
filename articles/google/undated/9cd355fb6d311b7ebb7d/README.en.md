# Gemini Robotics-ER 2 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ee70c1f2fed8ff9f57327eff04a6c252adee215e564524de5fd7dd018751c63b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 30 July 2026

The report introduces Gemini Robotics ER (Embodied Reasoning) 2, a vision-language model with enhanced spatial, temporal, and physical reasoning, built on Gemini 3.5 Flash and trained on Gemini 3.5 training data plus datasets related to embodied reasoning tasks. Inputs support interleaved text, image, video, and audio with a context window up to 128k; output is text up to 64K tokens. It was trained on Google TPUs with a JAX and ML Pathways software stack, and is distributed via Google AI Studio, the Gemini API, and the Gemini Enterprise Agent Platform (private preview). It focuses on robotics-related reasoning, including visual, spatial, and temporal understanding, tool orchestration, and success detection for physical agents; evaluation and safety evaluation results point to Figures 1-4 and 5 in the release post, and the report itself lists no specific numbers.

## Practical use

Useful for quickly learning the model's input/output specs, architecture basis, training hardware and software stack, distribution channels, and intended and prohibited uses in robotics scenarios (e.g., safety-critical areas like healthcare and transportation).

## Evidence and limitations

The report provides no specific evaluation figures or known-limitation details, which must be obtained from the release post and the Gemini 3.5 Flash model card. Use must comply with the terms of service, and the model may not be used in safety-critical applications where failure could cause death, personal injury, or property damage.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-ER-2-Model-Card.pdf)
