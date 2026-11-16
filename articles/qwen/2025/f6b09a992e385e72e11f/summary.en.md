---
article_id: f6b09a992e385e72e11f
source_content_hash: f3213767169be9f77f7203910b67b74d1a001ea908e10e27d627cc782668cb48
source_summary_hash: 50e4dd8348e04b641c101d685ba24cfe27ecc42a5e531056eab4a8d00c39b47e
generated_at: '2026-11-16T08:45:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: supports 3-second voice cloning, and can generate speech in 10 major
  languages
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:40+00:00'
  input_hash: 4ea7efaf240cef6c3658c3a7ca58d446946f3cde226c4d856e88dda8206f57e5
---

# Qwen3-TTS Steps Up: Voice Cloning and Voice Design!

The Qwen3-TTS family adds two models: Qwen3-TTS-VD-Flash creates custom voices from natural-language descriptions with control over timbre, prosody, emotion, and persona, while Qwen3-TTS-VC-Flash clones a voice from roughly 3 seconds of reference audio and can generate speech in 10 languages including Chinese, English, Japanese, and French. The blog reports that VD-Flash outperforms GPT-4o-mini-tts and Mimo-audio-7b-instruct overall on InstructTTS-Eval and beats Gemini-2.5-pro-preview-tts in role-play tests, while VC-Flash achieves a lower average word error rate (WER) than MiniMax, ElevenLabs, and GPT-4o-Audio-Preview on the MiniMax TTS multilingual test set. Both models are available via the Qwen API, with complete Python examples in the blog.

## Practical use

Readers can learn the models' capabilities, benchmark results, and usage; the example code directly supports creating custom voices, cloning voices, and real-time streaming speech synthesis, useful for evaluating TTS options or integrating into voice-generation applications.

## Evidence and limitations

The evaluation results are self-reported by the Qwen team without third-party replication; WER is based only on the MiniMax TTS multilingual test set, and no specific figures or evaluation details for InstructTTS-Eval are disclosed. Fun demos such as animal voice cloning should be verified by user testing.

[Source](https://qwen.ai/blog?id=qwen3-tts-vc-voicedesign)
