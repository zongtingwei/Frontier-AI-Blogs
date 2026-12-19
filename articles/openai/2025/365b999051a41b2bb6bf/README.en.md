# Thinking with Images

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-16

The blog describes how OpenAI's o3 and o4-mini are the first to 'think with images' in their chain-of-thought: the models can call image-processing tools such as cropping, zooming, and rotating on user-uploaded images, natively combining visual and textual reasoning without a separate specialized model. OpenAI reports that the models beat their predecessors on multimodal benchmarks including MMMU, MathVista, CharXiv, VLMs are Blind, and V*, reaching 95.7% accuracy on V*. The blog also lists three limitations: overly long reasoning chains, basic perception errors, and inconsistent results across repeated attempts.

## Practical use

Useful for understanding typical use cases for visual reasoning models at the time (e.g., uploading photos of problems for step-by-step explanations, or locating the root cause of build errors from screenshots) and for seeing multimodal benchmark scores. The explicitly listed limitations serve as a reference checklist when evaluating the reliability of image-reasoning models.

## Evidence and limitations

The information reflects the April 2025 release; o3 and o4-mini have since been removed from ChatGPT and deprecated in the API. Benchmark results are officially self-reported, and some results were updated on April 16, 2025 due to a system prompt change; the examples were all produced by o3, and performance on multimodal benchmarks does not necessarily equal real-world effectiveness.

[Source](https://openai.com/index/thinking-with-images)
