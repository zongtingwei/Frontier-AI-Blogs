# Qwen3-ASR Technical Report

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/492996412f932d854ac928d55e0dabe0c7740c030ade79659ae6088b0e278661.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-01-29

The Qwen3-ASR technical report introduces two integrated speech recognition models post-trained from Qwen3-Omni (Qwen3-ASR-1.7B and Qwen3-ASR-0.6B), supporting language ID and ASR across 30 languages plus 22 Chinese dialects, up to 1200 seconds of audio per inference, unified streaming/offline inference, and sung-vocal transcription with background music. Training has four stages: AuT pretraining (~40M hours of pseudo-labeled data, mostly Chinese/English), Omni multimodal pretraining (3T tokens), ASR SFT with context biasing and non-speech data (the model does not follow prompt instructions to avoid prompt injection), and GSPO-based RL (~50k utterances). The 1.7B model is best among open-source ASR models and comparable to the strongest commercial APIs (e.g., WenetSpeech meeting CER 5.88; internal 22-dialect conversation WER 15.94), while the 0.6B model offers the best accuracy-efficiency trade-off (128-concurrency TTFT 92ms, RTF 0.064, throughput of 2000 seconds of audio per second on vLLM v0.14.0, bfloat16). The report also introduces Qwen3-ForcedAligner-0.6B, the first non-autoregressive forced aligner based on a large audio-language model, predicting word/character-level timestamps via slot filling for 11 languages up to 300s including cross-lingual cases; it achieves a cumulative average shift (AAS) of 32.4ms on human-annotated tests, 67%–77% lower than other aligners, with larger gains on long audio (Concat-300s 24.8ms versus substantially degraded baselines). All three models are open-sourced under Apache 2.0 with inference and fine-tuning frameworks.

## Practical use

Useful for understanding LALM-paradigm ASR architecture and the four-stage training pipeline, including concrete practices like context biasing and GSPO RL. Developers can use it for model selection (1.7B for accuracy, 0.6B for edge and high-concurrency use), replicate streaming inference and multi-granularity timestamp alignment, or reference the internal robustness evaluation protocol; the open weights and code can be applied directly to subtitle generation and transcription annotation.

## Evidence and limitations

Performance claims come mainly from the authors' own internal test sets and self-selected baselines, with some commercial API results obtained by the authors themselves and no third-party replication. The 1.7B model trails Whisper-large-v3 on all 30 Fleurs languages with gaps on long-tail languages; the 0.6B is not optimal on some dialect and multilingual subsets; the aligner's training relies on MFA pseudo-labels the report itself describes as noisy and systematically biased; and efficiency numbers depend on a specific vLLM version and single hardware setup.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen3-ASR/main/assets/Qwen3_ASR.pdf)
