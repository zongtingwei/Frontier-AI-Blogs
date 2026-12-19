---
article_id: 2b132b9f05ef7a4e30d5
source_content_hash: 0294127e2721eecb612ba7d3ed593458966b6f82b9ebbbc07b0cbc73e52943ea
source_summary_hash: c89177d8ccb9e4156ba6ab8c583f4a949d410af0b62ced6df26b5283798fa685
generated_at: '2026-12-19T06:35:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: trained on 680,000 hours of multilingual and multitask supervised data
  collected from the web
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:19+00:00'
  input_hash: 43e34aa4beeddaa155e7504ad9bf78c0f6c423cc9bc37f8f88c8bf06b234890a
---

# Introducing Whisper

OpenAI's 2022 blog introduces Whisper, an automatic speech recognition system trained on 680,000 hours of multilingual, multitask supervised data collected from the web. It uses an encoder-decoder Transformer; audio is chunked into 30-second segments, converted to log-Mel spectrograms, and passed to the encoder. The model handles multilingual transcription, translation to English, language identification, and phrase-level timestamps, and OpenAI open-sourced the model and inference code. About one-third of the audio is non-English; Whisper underperforms specialized models on benchmarks like LibriSpeech, but its zero-shot cross-dataset error rate is 50% lower than those models, and it beat the then-supervised SOTA zero-shot on CoVoST2 English translation.

## Practical use

Useful for understanding Whisper's training data scale, architecture, and zero-shot robustness when evaluating transcription or English-translation use cases, or as a starting point for further development and research on the open-source model.

## Evidence and limitations

Content reflects the 2022 release and does not represent current capabilities; performance figures are company-reported, with no breakdowns for specific accents, noise, or technical language, and the model is not superior on LibriSpeech.

[Source](https://openai.com/index/whisper)
