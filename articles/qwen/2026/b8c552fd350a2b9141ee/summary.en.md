---
article_id: b8c552fd350a2b9141ee
source_content_hash: 2dbf5ec98961eafa32d65a5df1bb9c777d454a1f24b6fa17ea828cc07946af41
source_summary_hash: 2b87c353c5046326e3a8fcf96bc15576958d5a7359716d18d99355a8a37a5712
generated_at: '2026-11-16T08:45:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves state-of-the-art performance among open-sourced ASR models
  and is competitive with the strongest proprietary commercial APIs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:44+00:00'
  input_hash: 39f0eb47307711cb3e72c7e7ae0db0829a0975719d78632e79b00844ebf02584
---

# Qwen3-ASR & Qwen3-ForcedAligner Open Sourced: Robust, Streaming and Multilingual

The Qwen team has open sourced three speech models: Qwen3-ASR-1.7B and 0.6B, which support language identification and speech recognition in 30 languages and 22 Chinese dialects, trained on Qwen3-Omni; and Qwen3-ForcedAligner-0.6B, a non-autoregressive timestamp prediction model supporting text-audio alignment in 11 languages. The blog reports that the 1.7B version achieves SOTA among open-source ASR models on open and internal benchmarks, with comparisons against several commercial APIs; the 0.6B version has an average first-token latency as low as 92 ms in online async mode at concurrency 128 and can transcribe 2000 seconds of audio in under 1 second. Timestamp accuracy experiments show the aligner outperforms Nemo-Forced-Aligner, WhisperX, and Monotonic-Aligner.

## Practical use

Useful for evaluating and selecting open-source ASR and forced alignment models: the 1.7B benchmark comparisons suit scenarios needing multilingual/dialect support, transcription of songs with background music, or long audio (up to 20 minutes per clip); the 0.6B efficiency data suit latency- and throughput-sensitive deployments; ForcedAligner suits word-level timestamp needs. All three model weights and a vLLM-based inference-finetuning framework are released under Apache 2.0.

## Evidence and limitations

Performance comparisons are mostly official self-reported internal and public benchmark results, and some commercial API comparisons were based on those APIs' versions at the time. The 0.6B throughput figures (e.g., transcribing 5 hours of audio at concurrency 128) depend on a specific online async mode and deployment conditions and will vary with hardware and use case; ForcedAligner supports only speech audio and clips up to 5 minutes.

[Source](https://qwen.ai/blog?id=qwen3asr)
