# Gemma 3 open models: multimodality, long context and image safety checking

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-03-12

The blog introduced the Gemma 3 open model family in 1B, 4B, 12B and 27B sizes, describing image, text and short-video understanding, a 128k context window, function calling, structured output and official quantized versions. Google reported that it surpassed some larger models in preliminary human preference evaluations on LMArena, with out-of-the-box support for over 35 languages and pretrained support for over 140; it also introduced ShieldGemma 2, a 4B image safety checker labeling dangerous, sexually explicit and violent content.

## Practical use

A reference for selecting open models according to hardware constraints, planning multilingual or multimodal applications, and incorporating image safety classification, with pointers to fine-tuning tools and deployment options.

## Evidence and limitations

The ranking reflects preliminary human preference evaluations, not performance on every task. The prose states that the 27B model needs only one GPU, while the supplied image alternative text says eight GPUs, an internal inconsistency. The article does not specify capability boundaries for each model size, and its safety conclusions are limited to the evaluations Google describes.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-3)
