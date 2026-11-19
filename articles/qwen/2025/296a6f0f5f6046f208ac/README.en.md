# Qwen2.5-Omni Technical Report: End-to-End Multimodal Model with Thinker-Talker Architecture

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/e0c9e0042ad20bc0c95cbbfc96f63f4ff1f28727c5b32973e7fd597557b6b15f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-03-26

The report presents Qwen2.5-Omni, an end-to-end unified multimodal model that perceives text, images, audio, and video while generating text and natural speech in a streaming manner. Architecturally, it introduces TMRoPE positional encoding, which aligns audio and video timestamps via time interleaving (one time ID per 40ms, with audio/video representations interleaved in 2-second blocks), and a Thinker-Talker architecture where the Thinker (an LLM) handles text generation and the Talker (a dual-track autoregressive Transformer) generates speech tokens directly from the Thinker's hidden representations without character-level or timestamp alignment to text. The audio/visual encoders use block-based processing supporting chunked prefill, and streaming codec-to-waveform generation uses a sliding-window DiT (receptive field limited to 4 blocks) plus BigVGAN. Training proceeds in three stages: training the two encoders with the LLM frozen, unfreezing all parameters (adding roughly 800B image/video tokens, 300B audio tokens, and 100B tokens with audio-video), and finally training with 32k sequence length. On evaluation, the 7B model's text capability falls between Qwen2-7B and Qwen2.5-7B; audio understanding and reasoning (e.g., MMAU average 65.60, VoiceBench average 74.12) exceed models like Qwen2-Audio; image and video understanding is on par with Qwen2.5-VL-7B; OmniBench reaches 56.13%, listed as the best at the time of the report; zero-shot speech generation achieves WER of 1.42%/2.33%/6.54% on seed-tts-eval test-zh/test-en/test-hard, with speaker fine-tuning bringing NMOS close to human voices. The report notes that video OCR and joint audio-video understanding remain open directions.

## Practical use

Useful for understanding engineering approaches to unified multimodal models: positional encoding for audio-video time alignment, the decoupled Thinker-Talker text/speech architecture, low-latency streaming inference (chunked encoding, sliding-window DiT), multi-stage training data mixing, and the use of DPO/reinforcement learning to stabilize speech generation; the tables serve as a comparison reference for similar-scale models across text, audio, image, video, and speech synthesis benchmarks.

## Evidence and limitations

All results are the report's official self-evaluation, dated 2025-03-26, at 7B scale; speech generation evaluation is focused on SEED-benchmark TTS-style text-to-speech and lacks complete assessment of real-time conversational scenarios. Some benchmarks (e.g., an internal speech instruction benchmark) have undisclosed details, and the report gives no quantitative online latency figures.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen2.5-Omni/main/assets/Qwen2.5_Omni.pdf)
