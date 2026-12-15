# Nano Banana 3 Model Card: Multimodal Image Generation and Editing Model Report

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c464964b2d4cb6eae7b7d32c5b6de4d78893685f98280d72139852df6588969b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-08

The report describes Nano Banana 3, a natively multimodal model in the Gemini 3 series adapted from Gemini 3.6 Flash, accepting text and image input with a 1M-token image-input context window and outputs of images (4K tokens) and text (64K tokens). In December 2026 evaluations, it led Nano Banana 2.1 and GPT-Image-2.5 Sunburst on several internal benchmarks (world knowledge 0.776, text rendering 0.716, transparency 0.93, Agentic Thinking 0.601, precise editing 0.824; Elo-type scores: character consistency 1053, ink editing 1072, layered decomposition 1109), though stylization (1040) fell below Nano Banana 2.1 (1098) and color control (1033) below GPT-Image-2.5 (1146). Known limitations include blurry small-font text rendering, imperfect character consistency, incomplete instruction following in ink editing, pose artifacts for rare subjects, left-right spatial confusion, and weaknesses in world knowledge, 3D reasoning, and factuality; safety performance is similar to or better than Gemini 3 Flash, outputs carry SynthID watermarks and C2PA credentials, and the knowledge cutoff is March 2026 (some domains possibly only to January 2025).

## Practical use

Useful for understanding the model's capabilities, distribution channels (Gemini app, AI Studio, Gemini API, Google Workspace, etc.), input/output specs, benchmark scores, and known quality defects—helping developers choose models, set prompting strategies (e.g., avoiding long small-font text), and check watermarking and usage policy limits.

## Evidence and limitations

Evaluations are Google-reported internal benchmarks from December 2026, with competitor comparisons based on internal methods rather than public third-party replication; text rendering and factuality figures come from automated AutoRater assessment. Some capabilities rely on other Gemini models (e.g., Gemini 4 Hydrogen), related safety assessments are indirect inferences, and the model card may change with version updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Nano-Banana-3-Model-Card.pdf)
