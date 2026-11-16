# Gemma 4 open models: four sizes, multimodality and local deployment

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-02

The blog introduced Gemma 4 under the Apache 2.0 license in E2B, E4B, 26B MoE and 31B Dense variants; Google reported that the latter two ranked sixth and third, respectively, among open models on the Arena text leaderboard at the time. All variants supported images, video, function calling and structured JSON, while the edge variants additionally supported audio input, with context windows of 128K for edge models and up to 256K for larger models. The 26B model activated 3.8 billion parameters per inference, and the larger models' unquantized bfloat16 weights could fit on a single 80GB H100.

## Practical use

The article helps compare edge and workstation deployment options by context length, audio-input requirements and GPU memory, while its license, weight sources and tool ecosystem provide references for local inference or task-specific fine-tuning.

## Evidence and limitations

Leaderboard positions were a snapshot, and performance and near-zero-latency statements were official claims; the article text did not present full evaluation conditions. BgGPT and Cell2Sentence-Scale were previous customization examples, not validation results for Gemma 4, and the mention of cancer therapy provided no evidence of clinical efficacy.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4)
