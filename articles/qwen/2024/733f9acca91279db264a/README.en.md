# Qwen2-VL: Enhanced Image, Video, and Visual-Agent Capabilities

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-08-29

The blog introduces Qwen2-VL based on Qwen2, open-sourcing the 2B and 7B models under Apache 2.0 and providing a 72B API. The model supports images at varied resolutions, multiple images, videos longer than 20 minutes, multilingual text in images, and visual-agent interactions with function calling. Its architecture adds Naive Dynamic Resolution and M-ROPE, and the blog reports strong results on visual, document, video, and agent benchmarks with examples for Transformers, vLLM, and the API.

## Practical use

It can support image and video question answering, document and table understanding, chart analysis, visual code-problem solving, and visual interactions connected to external tools.

## Evidence and limitations

The blog states that the model cannot extract audio from videos and that its knowledge is current only through June 2023. It does not guarantee complete accuracy on complex instructions or scenarios and is relatively weak at counting, character recognition, and 3D spatial awareness. The 72B version is provided through an API, while 2B and 7B are open-source models with different access and licensing arrangements.

[Source](https://qwenlm.github.io/blog/qwen2-vl)
