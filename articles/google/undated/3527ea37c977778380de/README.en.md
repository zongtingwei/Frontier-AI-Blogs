# Gemini 2.0 Flash-Lite Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/fafcad388912b4108943b9332399c34e55001e102cb67432a78e32d05db62757.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 10 April 2025

Google's model card describes Gemini 2.0 Flash-Lite, positioned as the most cost-efficient model in the Gemini 2.0 series for low-cost workflows. It is a sparse Mixture-of-Experts Transformer accepting text, image, audio, and video input with a 1,048,576-token context window, 8,192-token output limit, and June 2024 knowledge cutoff, trained and served on sixth-generation Trillium TPUs with JAX and ML Pathways. Benchmarks show it outperforms Gemini 1.5 Flash on most benchmarks at the same speed and cost (e.g., MMLU-Pro 71.6% vs 67.3%, MATH 86.8%, MMMU 68.0%), though it trails 1.5 Flash on long-context MRCR (58.0% vs 71.9%) and LiveCodeBench v5 (28.9% vs 30.7%); safety evaluations mostly show lower violation rates than Gemini 1.5 Pro 002, with a small image-to-text regression, and the model has fewer features than Gemini 2.0 Flash.

## Practical use

Helps developers understand the model's positioning, input/output specs, and hardware, and use the cross-model benchmark tables (general, code, reasoning, math, multilingual, long context, image, audio, video) to judge its fit for low-cost, high-throughput applications; the safety results and known limitations support pre-deployment risk assessment.

## Evidence and limitations

Benchmark figures are Google's self-reported results, some marked Public Preview and subject to change; the model lacks some features of Gemini 2.0 Flash (e.g., multimodal API support), scores below Gemini 1.5 Flash on long-context MRCR and LiveCodeBench, has a June 2024 knowledge cutoff, and shares common base-model limits such as hallucination, over-refusal, and weaker causal understanding and complex logical reasoning.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-0-Flash-Lite-Model-Card.pdf)
