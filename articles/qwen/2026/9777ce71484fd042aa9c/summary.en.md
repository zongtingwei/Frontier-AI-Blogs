---
article_id: 9777ce71484fd042aa9c
source_content_hash: d2fa214824e4a6133a2a16542c0d031d0564423dcb2f0c08a4b217779d37e176
source_summary_hash: 81250ae294db4533cee2f38f579ffd3b747aec534451100b69d88ea2916f7e15
generated_at: '2026-12-16T16:48:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Trained on over 5 million hours of speech data, Qwen3-TTS achieves
  impressive performance across
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T16:49:35+00:00'
  input_hash: de27bb64ee667a110a26e0e0b299d5fd89af45f155bacc74adc73ca30881c023
---

# Qwen3-TTS Technical Report

The report introduces the Qwen3-TTS series of streaming text-to-speech models, built around two tokenizers: Qwen-TTS-Tokenizer-25Hz (a single-codebook semantic-acoustic hybrid based on Qwen2-Audio with block-wise DiT streaming decoding) and Qwen-TTS-Tokenizer-12Hz (a 12.5 Hz multi-codebook design with a semantic first layer and 15 RVQ acoustic layers, decoded with causal ConvNets). The models use a dual-track autoregressive architecture concatenating text and acoustic token channels; the 12Hz variant adds a Multi-Token Prediction module for residual codebooks, with first-packet latency as low as 97 ms (0.6B) and 101 ms (1.7B). Pretrained on over 5 million hours of speech in 10 languages, the models undergo three post-training stages (general, high-quality, long-context) plus DPO, rule-based reward (GSPO), and speaker fine-tuning; Qwen3-TTS-12Hz-1.7B reaches WER 1.24 on Seed-TTS test-en, beats CosyVoice 3 and Seed-TTS, cuts zh-to-ko cross-lingual error to 4.82 (vs CosyVoice3's 14.4, ~66% lower), exceeds MiniMax and ElevenLabs on speaker similarity across all 10 languages, and stably generates speech over 10 minutes long (25Hz-1.7B WER 1.517 zh / 1.225 en on an internal 200–2000-word Chinese-English dataset), while the 12Hz tokenizer outperforms Mimi on LibriSpeech test-clean reconstruction (PESQ_WB 3.21, SIM 0.95).

## Practical use

Useful for understanding dual-tokenizer and dual-track architecture designs, multi-stage training, and alignment strategies for low-latency streaming TTS; it provides six evaluation categories (tokenizer reconstruction, zero-shot cloning, multilingual, cross-lingual, instruction control via InstructTTSEval, target-speaker, and long-form speech) for comparison, and models and tokenizers are released under Apache 2.0 for reproducibility.

## Evidence and limitations

Evaluations rely mainly on objective metrics such as WER, speaker similarity, and APS/DSD/RP, with subjective comparisons based on the report's own benchmarks; the long-form dataset is internally constructed, and Gemini models remain the reported ceiling for instruction control. Variants differ by task (e.g., relatively higher WER on some languages like Japanese and French), and efficiency numbers were measured under a specific vLLM configuration on a single hardware setup, so they may not generalize.

[Source](https://raw.githubusercontent.com/QwenLM/Qwen3-TTS/main/assets/Qwen3_TTS.pdf)
