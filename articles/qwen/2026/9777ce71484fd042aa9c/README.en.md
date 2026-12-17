# Qwen3-TTS Technical Report

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/b818867cf8f190185eae83238bde3adfc0c47c1864e587efdc59ee8ab5c7d0cb.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-01-22

The report introduces the Qwen3-TTS series of streaming text-to-speech models, built around two tokenizers: Qwen-TTS-Tokenizer-25Hz (a single-codebook semantic-acoustic hybrid based on Qwen2-Audio with block-wise DiT streaming decoding) and Qwen-TTS-Tokenizer-12Hz (a 12.5 Hz multi-codebook design with a semantic first layer and 15 RVQ acoustic layers, decoded with causal ConvNets). The models use a dual-track autoregressive architecture concatenating text and acoustic token channels; the 12Hz variant adds a Multi-Token Prediction module for residual codebooks, with first-packet latency as low as 97 ms (0.6B) and 101 ms (1.7B). Pretrained on over 5 million hours of speech in 10 languages, the models undergo three post-training stages (general, high-quality, long-context) plus DPO, rule-based reward (GSPO), and speaker fine-tuning; Qwen3-TTS-12Hz-1.7B reaches WER 1.24 on Seed-TTS test-en, beats CosyVoice 3 and Seed-TTS, cuts zh-to-ko cross-lingual error to 4.82 (vs CosyVoice3's 14.4, ~66% lower), exceeds MiniMax and ElevenLabs on speaker similarity across all 10 languages, and stably generates speech over 10 minutes long (25Hz-1.7B WER 1.517 zh / 1.225 en on an internal 200–2000-word Chinese-English dataset), while the 12Hz tokenizer outperforms Mimi on LibriSpeech test-clean reconstruction (PESQ_WB 3.21, SIM 0.95).

## Practical use

Useful for understanding dual-tokenizer and dual-track architecture designs, multi-stage training, and alignment strategies for low-latency streaming TTS; it provides six evaluation categories (tokenizer reconstruction, zero-shot cloning, multilingual, cross-lingual, instruction control via InstructTTSEval, target-speaker, and long-form speech) for comparison, and models and tokenizers are released under Apache 2.0 for reproducibility.

## Evidence and limitations

Evaluations rely mainly on objective metrics such as WER, speaker similarity, and APS/DSD/RP, with subjective comparisons based on the report's own benchmarks; the long-form dataset is internally constructed, and Gemini models remain the reported ceiling for instruction control. Variants differ by task (e.g., relatively higher WER on some languages like Japanese and French), and efficiency numbers were measured under a specific vLLM configuration on a single hardware setup, so they may not generalize.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen3-TTS/main/assets/Qwen3_TTS.pdf)
