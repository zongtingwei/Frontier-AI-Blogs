# Lyria 3 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/aaee77c7f6f1a01a49c272d3372ead8b4dba2009e472296863716be7044760d8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-18

The report introduces Lyria 3, a music generation system that synthesizes high-quality music audio from text prompts and outputs lyrics, using a latent diffusion architecture applied to temporal audio latent representations. Training used audio datasets with text annotations of varying detail, filtered for deduplication, safety, and quality, on Google TPUs with JAX and ML Pathways. An evaluation framework co-developed with music experts compared Lyria 3 to several models including Lyria 2 across music quality and aesthetics, vocal quality, audio fidelity, and prompt adherence; Lyria 3 showed significantly improved audio fidelity over Lyria 2 and more accurate adherence to both simple and complex instructions when generating with lyrics. The report covers distribution via Gemini App, Google Cloud/Vertex AI, and YouTube, plus prohibited uses and safety measures.

## Practical use

Developers can learn Lyria 3's input/output formats, architecture, training data processing, distribution channels, prohibited-use policies, and safety mitigations (such as data filtering, SFT, RLHF, and SynthID watermarking), helping them assess compliance and known limitations before using the API.

## Evidence and limitations

The report does not disclose training data size, model parameter counts, training date details, or specific numerical evaluation benchmark results; evaluations are Google-reported human and automated comparisons limited to the stated dimensions. The model card covers Lyria 3 and subsequent versions and may change with updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Lyria-3-Model-Card.pdf)
