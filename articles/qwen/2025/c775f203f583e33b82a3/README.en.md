# Qwen-TTS: Bilingual and Chinese-Dialect Text-to-Speech

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-27

The blog introduces Qwen-TTS (qwen-tts-latest or qwen-tts-2025-05-22) via the Qwen API, trained on over millions of hours of speech and claimed to reach human-level naturalness and expressiveness, automatically adjusting prosody, pacing and emotion to input text. At the time it supported 7 Chinese-English bilingual voices, including dialect voices Dylan (Pekingese), Jada (Shanghainese) and Sunny (Sichuanese). Official SeedTTS-Eval metrics report WER and SIM per voice, e.g., Cherry's Chinese WER of 1.209.

## Practical use

Includes a complete dashscope SDK code example for speech synthesis and audio download, useful for generating speech for Chinese, English and dialect text; SeedTTS-Eval metrics allow comparing accuracy and similarity across voices.

## Evidence and limitations

Naturalness claims rest on officially reported benchmark metrics, not subjective listening tests; the dialect and voice lineup reflects the blog's release time, with more languages not yet available then.

[Source](https://qwenlm.github.io/blog/qwen-tts)
