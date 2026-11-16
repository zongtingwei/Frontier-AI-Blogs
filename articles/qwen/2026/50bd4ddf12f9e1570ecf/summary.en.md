---
article_id: 50bd4ddf12f9e1570ecf
source_content_hash: a3cf17afd8144f3fa25fef0e6319dc96fc47035945926e3080beef901e3c3cf3
source_summary_hash: f1723f80f6555a109f3531a74931ad6d0f4767c0d98a17448441b34916bbff46
generated_at: '2026-11-16T08:45:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'The entire Qwen3-TTS multi-codebook model series is now open-sourced,
  featuring two sizes: 1.7B and 0.6B.'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:41+00:00'
  input_hash: e5f27e7522cd4965d491e00be5f34f048754f4418cf81a52c1628b75e9359438
---

# Qwen3-TTS Family Open Sourced: Voice Design, Cloning, and Generation

The blog announces the open-sourcing of the Qwen3-TTS multi-codebook speech generation model family, in 1.7B and 0.6B sizes, spanning VoiceDesign, CustomVoice, and Base models. Features include voice cloning from 3 seconds of reference audio, natural-language voice design, style instruction control, and streaming generation, with first-packet latency as low as 97ms and support for 10 languages including Chinese, English, Japanese, and Korean, plus dialects. The architecture uses the in-house Qwen3-TTS-Tokenizer-12Hz encoder with a lightweight non-DiT end-to-end design; official evaluations report an average WER of 1.835% and speaker similarity of 0.789 on Seed-tts-eval across ten languages for voice cloning, surpassing comparison models such as MiniMax and ElevenLabs.

## Practical use

Developers can learn which model fits which use case: VoiceDesign for creating voices from text descriptions, CustomVoice for style and cross-lingual control with 9 preset voices, and Base for quick cloning and fine-tuning. The evaluation metrics also help with choosing model size and applying the models to scenarios like real-time interaction or long-text reading.

## Evidence and limitations

Performance figures are Qwen's own reported results (InstructTTS-Eval, Seed-tts-eval, LibriSpeech, etc.), and the blog does not state whether third-party independent verification exists. Latency and WER numbers depend on their test conditions and actual results vary by scenario; the blog links to sample audio and tables, which are not included in this text.

[Source](https://qwen.ai/blog?id=qwen3tts-0115)
