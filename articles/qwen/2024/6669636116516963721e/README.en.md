# Qwen2-Audio: Voice Chat and Audio Analysis

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-08-09

Qwen2-Audio is an audio-language model that accepts audio and text inputs and generates text. The blog describes voice chat without an ASR module and audio analysis of speech, sounds, and music with text instructions. It introduces the open-weight Qwen2-Audio-7B and Qwen2-Audio-7B-Instruct models, reporting benchmark comparisons on LibriSpeech, Common Voice 15, Fleurs, Aishell2, CoVoST2, Meld, Vocalsound, and AIR-Benchmark. The training pipeline combines an audio encoder with the Qwen language model, multitask pretraining for audio-language alignment, supervised fine-tuning, and direct preference optimization, with support for more than eight languages and dialects.

## Practical use

The models can be applied to voice instruction understanding, speech translation, spoken-content recognition, sound-event analysis, and multi-turn audio question answering. The post also provides Hugging Face Transformers loading and inference examples.

## Evidence and limitations

The performance claims are based on the benchmark evaluations and examples reported in the blog; complete table values and independent reproduction are not provided here. Support for audio longer than 30 seconds is described as a future plan, and example outputs do not guarantee correctness for all audio conditions.

[Source](https://qwenlm.github.io/blog/qwen2-audio)
