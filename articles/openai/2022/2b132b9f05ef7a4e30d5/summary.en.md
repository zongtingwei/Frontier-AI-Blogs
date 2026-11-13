---
article_id: 2b132b9f05ef7a4e30d5
source_content_hash: 7e2043f4b321d3eebecdc4a89f3a7805f3b1954a5bb2a7be1b1451c493c51043
source_summary_hash: 77e9cc648266dc4e5552003fbb0349cfcf426c72fc2f77167c6859fc121c67b6
generated_at: '2026-11-13T10:50:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Input audio is split into 30-second chunks, converted into a log-Mel
  spectrogram
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:08+00:00'
  input_hash: 0956ced937cc1d85ce19a95651d9fade9979d14438f4a5ed10767f2667d53844
---

# Introducing Whisper

The article introduces and open-sources Whisper, trained on 680,000 hours of multilingual, multitask supervised data collected from the web, supporting multilingual transcription and translation into English. Its encoder-decoder Transformer splits audio into 30-second chunks and uses special tokens to control the recognized language, timestamps, and translation tasks; OpenAI reports 50% fewer errors than the compared specialized models in cross-dataset zero-shot evaluation, though it does not outperform specialized models on LibriSpeech.

## Practical use

Provides the model architecture, training approach, and publicly available code and model entry points at the time for speech interfaces, cross-language transcription, and robust speech processing research.

## Evidence and limitations

Cross-dataset results cannot be taken as equal gains across all languages and settings; the article emphasizes translation into English and does not demonstrate translation between arbitrary languages.

[Source](https://openai.com/index/whisper)
