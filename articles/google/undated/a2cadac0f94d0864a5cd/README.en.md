# Gemini Omni Flash Model Card: A Technical Report on a Conversational Video Generation and Editing Model

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/6cc6e2aafcb8202d367ae36a85e12af0db7c4007b5c029b24a0559f7523475ef.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 27 August 2026

The report describes Gemini Omni Flash and its Gemini Omni 1.1 Flash version, transformer-based natively multimodal models that accept text, image, audio, and video inputs and output high-resolution video with audio, supporting conversational video editing. Training data span audio, video, images, and text, with video accompanied by captions of varying detail, filtered for compliance, safety, and quality and semantically deduplicated; training used Google TPUs with JAX and ML Pathways. The report states the model follows simple and complex instructions and simulates real-world physics, and is distributed via the Gemini App, YouTube, and Google Flow; safety measures include in-training evaluation, human and automated red-teaming, pre-release ethics and safety review, production filters in post-training, and SynthID digital watermarking of generated content.

## Practical use

Helps developers understand the model's input/output specifications, training and safety evaluation processes, distribution channels, and usage restrictions, for assessing its suitability for video generation and conversational editing and for staying within Google's generative AI prohibited-use policies.

## Evidence and limitations

The report is an official self-description and provides no quantitative benchmark results or comparisons; editing people's voices is currently restricted; known limitations include editing consistency, complex motion scenarios, and precise text rendering; the model card may be revised with future versions.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Omni-Flash-Model-Card.pdf)
