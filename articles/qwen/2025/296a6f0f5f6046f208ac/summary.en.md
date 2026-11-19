---
article_id: 296a6f0f5f6046f208ac
source_content_hash: 6a20560c3786685b747a2d61b4350061c9800a964108455d456d38cbcb3954ab
source_summary_hash: 91f951d20915dc435c56a3612ef4be78cbda968552dee3a255d819d8c245e122
generated_at: '2026-11-19T05:33:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Thinker functions as a large language model tasked with text generation,
  while Talker is a dual-track
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:20+00:00'
  input_hash: 36caeb1999a4b4f7fff7dec97c6b2794519d177f27a44632c98fe57c33da3060
---

# Qwen2.5-Omni Technical Report: End-to-End Multimodal Model with Thinker-Talker Architecture

The report presents Qwen2.5-Omni, an end-to-end unified multimodal model that perceives text, images, audio, and video while generating text and natural speech in a streaming manner. Architecturally, it introduces TMRoPE positional encoding, which aligns audio and video timestamps via time interleaving (one time ID per 40ms, with audio/video representations interleaved in 2-second blocks), and a Thinker-Talker architecture where the Thinker (an LLM) handles text generation and the Talker (a dual-track autoregressive Transformer) generates speech tokens directly from the Thinker's hidden representations without character-level or timestamp alignment to text. The audio/visual encoders use block-based processing supporting chunked prefill, and streaming codec-to-waveform generation uses a sliding-window DiT (receptive field limited to 4 blocks) plus BigVGAN. Training proceeds in three stages: training the two encoders with the LLM frozen, unfreezing all parameters (adding roughly 800B image/video tokens, 300B audio tokens, and 100B tokens with audio-video), and finally training with 32k sequence length. On evaluation, the 7B model's text capability falls between Qwen2-7B and Qwen2.5-7B; audio understanding and reasoning (e.g., MMAU average 65.60, VoiceBench average 74.12) exceed models like Qwen2-Audio; image and video understanding is on par with Qwen2.5-VL-7B; OmniBench reaches 56.13%, listed as the best at the time of the report; zero-shot speech generation achieves WER of 1.42%/2.33%/6.54% on seed-tts-eval test-zh/test-en/test-hard, with speaker fine-tuning bringing NMOS close to human voices. The report notes that video OCR and joint audio-video understanding remain open directions.

## Practical use

Useful for understanding engineering approaches to unified multimodal models: positional encoding for audio-video time alignment, the decoupled Thinker-Talker text/speech architecture, low-latency streaming inference (chunked encoding, sliding-window DiT), multi-stage training data mixing, and the use of DPO/reinforcement learning to stabilize speech generation; the tables serve as a comparison reference for similar-scale models across text, audio, image, video, and speech synthesis benchmarks.

## Evidence and limitations

All results are the report's official self-evaluation, dated 2025-03-26, at 7B scale; speech generation evaluation is focused on SEED-benchmark TTS-style text-to-speech and lacks complete assessment of real-time conversational scenarios. Some benchmarks (e.g., an internal speech instruction benchmark) have undisclosed details, and the report gives no quantitative online latency figures.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen2.5-Omni/main/assets/Qwen2.5_Omni.pdf)
