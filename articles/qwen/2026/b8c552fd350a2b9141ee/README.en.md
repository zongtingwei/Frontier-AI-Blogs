# Qwen3-ASR & Qwen3-ForcedAligner Open Sourced: Robust, Streaming and Multilingual

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-29

The Qwen team has open sourced three speech models: Qwen3-ASR-1.7B and 0.6B, which support language identification and speech recognition in 30 languages and 22 Chinese dialects, trained on Qwen3-Omni; and Qwen3-ForcedAligner-0.6B, a non-autoregressive timestamp prediction model supporting text-audio alignment in 11 languages. The blog reports that the 1.7B version achieves SOTA among open-source ASR models on open and internal benchmarks, with comparisons against several commercial APIs; the 0.6B version has an average first-token latency as low as 92 ms in online async mode at concurrency 128 and can transcribe 2000 seconds of audio in under 1 second. Timestamp accuracy experiments show the aligner outperforms Nemo-Forced-Aligner, WhisperX, and Monotonic-Aligner.

## Practical use

Useful for evaluating and selecting open-source ASR and forced alignment models: the 1.7B benchmark comparisons suit scenarios needing multilingual/dialect support, transcription of songs with background music, or long audio (up to 20 minutes per clip); the 0.6B efficiency data suit latency- and throughput-sensitive deployments; ForcedAligner suits word-level timestamp needs. All three model weights and a vLLM-based inference-finetuning framework are released under Apache 2.0.

## Evidence and limitations

Performance comparisons are mostly official self-reported internal and public benchmark results, and some commercial API comparisons were based on those APIs' versions at the time. The 0.6B throughput figures (e.g., transcribing 5 hours of audio at concurrency 128) depend on a specific online async mode and deployment conditions and will vary with hardware and use case; ForcedAligner supports only speech audio and clips up to 5 minutes.

[Source](https://qwen.ai/blog?id=qwen3asr)
