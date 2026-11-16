# Qwen3-TTS Family Open Sourced: Voice Design, Cloning, and Generation

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-22

The blog announces the open-sourcing of the Qwen3-TTS multi-codebook speech generation model family, in 1.7B and 0.6B sizes, spanning VoiceDesign, CustomVoice, and Base models. Features include voice cloning from 3 seconds of reference audio, natural-language voice design, style instruction control, and streaming generation, with first-packet latency as low as 97ms and support for 10 languages including Chinese, English, Japanese, and Korean, plus dialects. The architecture uses the in-house Qwen3-TTS-Tokenizer-12Hz encoder with a lightweight non-DiT end-to-end design; official evaluations report an average WER of 1.835% and speaker similarity of 0.789 on Seed-tts-eval across ten languages for voice cloning, surpassing comparison models such as MiniMax and ElevenLabs.

## Practical use

Developers can learn which model fits which use case: VoiceDesign for creating voices from text descriptions, CustomVoice for style and cross-lingual control with 9 preset voices, and Base for quick cloning and fine-tuning. The evaluation metrics also help with choosing model size and applying the models to scenarios like real-time interaction or long-text reading.

## Evidence and limitations

Performance figures are Qwen's own reported results (InstructTTS-Eval, Seed-tts-eval, LibriSpeech, etc.), and the blog does not state whether third-party independent verification exists. Latency and WER numbers depend on their test conditions and actual results vary by scenario; the blog links to sample audio and tables, which are not included in this text.

[Source](https://qwen.ai/blog?id=qwen3tts-0115)
