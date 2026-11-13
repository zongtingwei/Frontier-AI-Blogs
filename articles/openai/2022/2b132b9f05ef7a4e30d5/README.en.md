# Introducing Whisper

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-09-21

The article introduces and open-sources Whisper, trained on 680,000 hours of multilingual, multitask supervised data collected from the web, supporting multilingual transcription and translation into English. Its encoder-decoder Transformer splits audio into 30-second chunks and uses special tokens to control the recognized language, timestamps, and translation tasks; OpenAI reports 50% fewer errors than the compared specialized models in cross-dataset zero-shot evaluation, though it does not outperform specialized models on LibriSpeech.

## Practical use

Provides the model architecture, training approach, and publicly available code and model entry points at the time for speech interfaces, cross-language transcription, and robust speech processing research.

## Evidence and limitations

Cross-dataset results cannot be taken as equal gains across all languages and settings; the article emphasizes translation into English and does not demonstrate translation between arbitrary languages.

[Source](https://openai.com/index/whisper)
