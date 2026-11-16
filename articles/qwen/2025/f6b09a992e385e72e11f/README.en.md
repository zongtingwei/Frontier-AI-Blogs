# Qwen3-TTS Steps Up: Voice Cloning and Voice Design!

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-23

The Qwen3-TTS family adds two models: Qwen3-TTS-VD-Flash creates custom voices from natural-language descriptions with control over timbre, prosody, emotion, and persona, while Qwen3-TTS-VC-Flash clones a voice from roughly 3 seconds of reference audio and can generate speech in 10 languages including Chinese, English, Japanese, and French. The blog reports that VD-Flash outperforms GPT-4o-mini-tts and Mimo-audio-7b-instruct overall on InstructTTS-Eval and beats Gemini-2.5-pro-preview-tts in role-play tests, while VC-Flash achieves a lower average word error rate (WER) than MiniMax, ElevenLabs, and GPT-4o-Audio-Preview on the MiniMax TTS multilingual test set. Both models are available via the Qwen API, with complete Python examples in the blog.

## Practical use

Readers can learn the models' capabilities, benchmark results, and usage; the example code directly supports creating custom voices, cloning voices, and real-time streaming speech synthesis, useful for evaluating TTS options or integrating into voice-generation applications.

## Evidence and limitations

The evaluation results are self-reported by the Qwen team without third-party replication; WER is based only on the MiniMax TTS multilingual test set, and no specific figures or evaluation details for InstructTTS-Eval are disclosed. Fun demos such as animal voice cloning should be verified by user testing.

[Source](https://qwen.ai/blog?id=qwen3-tts-vc-voicedesign)
