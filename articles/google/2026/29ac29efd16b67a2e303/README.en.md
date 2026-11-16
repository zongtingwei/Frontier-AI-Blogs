# Lyria 3.5 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f384089931616399b100493943d436413af7d24013ec1ac40ecccec7d2d8565a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-18

Lyria 3.5 is a music generation model that produces audio and lyrics from text prompts using latent diffusion over temporal audio latents. Training data consisted of audio annotated with text captions of varying detail, preprocessed with deduplication, safety, and quality filtering, and trained with Google TPUs, JAX, and ML Pathways. Human and automatic evaluations built with music experts tested in- and out-of-distribution representation of concepts like genre, mood, and instruments against several models including Lyria 2, showing notably improved audio fidelity and more accurate adherence to simple and complex instructions when generating lyrics; it is distributed via Google Flow Music and API under Google's generative AI prohibited use policy, with safety measures including red-teaming, dataset filtering, supervised fine-tuning, RLHF and critic-based RL, and SynthID watermarking.

## Practical use

Details the architecture, training data processing, hardware/software stack, evaluation dimensions (musical quality, vocal quality, audio fidelity, prompt adherence), and safety mitigations, useful for assessing suitability and compliance boundaries for multi-genre music generation.

## Evidence and limitations

The report gives no specific evaluation numbers, benchmark details, or data scale; results are Google's self-reported comparisons (relative to Lyria 2) without third-party verification, and training data sources are described only as audio data without disclosure. Model availability depends on distribution channels and terms of service at release.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-3-5-Model-Card.pdf)
