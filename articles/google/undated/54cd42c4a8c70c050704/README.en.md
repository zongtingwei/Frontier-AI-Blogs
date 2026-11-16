# Gemini 2.0 Flash Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/b1575ae4e9dcbc6aef722adab208b9798d26dc39eb2fb63fc7d04bd47b9bd597.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 15 April 2025

The report introduces Gemini 2.0 Flash, a natively multimodal model in the Gemini 2.0 series built on a sparse Mixture-of-Experts Transformer architecture and improved from Gemini 1.5 Flash. It accepts text, image, audio, and video input with a 1,048,576-token context window, outputs 8,192 tokens of text (image output was experimental at the time), and was trained with Google TPUs, JAX, and ML Pathways on deduplicated, safety- and quality-filtered data. Benchmarks show Gemini 2.0 Flash (GA) scoring 77.6% on MMLU-Pro, 60.1% on GPQA diamond, 90.9% on MATH, 63.5% on HiddenMath, and 70.5% on long-context MRCR (1M) versus 82.6% for 1.5 Pro; it beats Gemini 1.5 Pro on most quality benchmarks at roughly twice the speed. Safety evaluations versus Gemini 1.5 Pro 002 showed a 1.0% drop in text-to-text violations and a 1.5% rise in image-to-text violations, with most modalities below 1.5 Pro but a small regression on image-to-text content policy; the main safety limitations are over-refusal and tone issues.

## Practical use

Readers can learn the model's input/output specs, architecture, specific benchmark scores, and safety evaluation methods, helping developers judge its fit for low-latency streaming, multimodal understanding, and agentic applications, and decide on upgrading from 1.5 Flash or 1.5 Pro.

## Evidence and limitations

The results are Google self-reported benchmark comparisons as of April 15, 2025, not third-party verified; safety scores come from automated evaluations, not human assessment or red-teaming. Knowledge cutoff is June 2024, the model shares common limitations like hallucination and weak causal, complex-logic, and counterfactual reasoning, and image output was experimental at publication.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Model-Card.pdf)
