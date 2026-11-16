---
article_id: 6669636116516963721e
source_content_hash: e6cdc327d7cd55cba6ab4d88bfd0a3cf22451507a8746826b9f26c1a5bf0e6b1
source_summary_hash: 2c9f7d1c108ffd5a19e1700fc7b38fea270faf27c9435881b030fef1f4a596b5
generated_at: '2026-11-16T13:01:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Qwen2-Audio, the next version of Qwen-Audio, which is capable of accepting
  audio and text inputs and generating text outputs
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:01:51+00:00'
  input_hash: 2d464c794804ce67d74c1973d1cb0c877445ef6f46f11ecba5ea106b1acd041b
---

# Qwen2-Audio: Voice Chat and Audio Analysis

Qwen2-Audio is an audio-language model that accepts audio and text inputs and generates text. The blog describes voice chat without an ASR module and audio analysis of speech, sounds, and music with text instructions. It introduces the open-weight Qwen2-Audio-7B and Qwen2-Audio-7B-Instruct models, reporting benchmark comparisons on LibriSpeech, Common Voice 15, Fleurs, Aishell2, CoVoST2, Meld, Vocalsound, and AIR-Benchmark. The training pipeline combines an audio encoder with the Qwen language model, multitask pretraining for audio-language alignment, supervised fine-tuning, and direct preference optimization, with support for more than eight languages and dialects.

## Practical use

The models can be applied to voice instruction understanding, speech translation, spoken-content recognition, sound-event analysis, and multi-turn audio question answering. The post also provides Hugging Face Transformers loading and inference examples.

## Evidence and limitations

The performance claims are based on the benchmark evaluations and examples reported in the blog; complete table values and independent reproduction are not provided here. Support for audio longer than 30 seconds is described as a future plan, and example outputs do not guarantee correctness for all audio conditions.

[Source](https://qwenlm.github.io/blog/qwen2-audio)
