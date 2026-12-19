# Introducing Whisper

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-09-21

OpenAI's 2022 blog introduces Whisper, an automatic speech recognition system trained on 680,000 hours of multilingual, multitask supervised data collected from the web. It uses an encoder-decoder Transformer; audio is chunked into 30-second segments, converted to log-Mel spectrograms, and passed to the encoder. The model handles multilingual transcription, translation to English, language identification, and phrase-level timestamps, and OpenAI open-sourced the model and inference code. About one-third of the audio is non-English; Whisper underperforms specialized models on benchmarks like LibriSpeech, but its zero-shot cross-dataset error rate is 50% lower than those models, and it beat the then-supervised SOTA zero-shot on CoVoST2 English translation.

## Practical use

Useful for understanding Whisper's training data scale, architecture, and zero-shot robustness when evaluating transcription or English-translation use cases, or as a starting point for further development and research on the open-source model.

## Evidence and limitations

Content reflects the 2022 release and does not represent current capabilities; performance figures are company-reported, with no breakdowns for specific accents, noise, or technical language, and the model is not superior on LibriSpeech.

[Source](https://openai.com/index/whisper)
