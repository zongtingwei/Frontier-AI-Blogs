---
article_id: c775f203f583e33b82a3
source_content_hash: 48add82d16e25ffc6424c5a396997a48389267dc8705a1d93137d1966ced702b
source_summary_hash: 9646b7144be14d0ebc3a8c997c4b5cab304da409460f324e7fb51f60a860e07c
generated_at: '2026-11-16T12:47:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Trained on a large-scale dataset encompassing over millions of hours
  of speech, Qwen-TTS achieves human-level naturalness and expressiveness
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:12+00:00'
  input_hash: 5b439e0b7a6adefab8c1d6ec6975c97290e7c5cc35796aad9a9c7232e5149143
---

# Qwen-TTS: Bilingual and Chinese-Dialect Text-to-Speech

The blog introduces Qwen-TTS (qwen-tts-latest or qwen-tts-2025-05-22) via the Qwen API, trained on over millions of hours of speech and claimed to reach human-level naturalness and expressiveness, automatically adjusting prosody, pacing and emotion to input text. At the time it supported 7 Chinese-English bilingual voices, including dialect voices Dylan (Pekingese), Jada (Shanghainese) and Sunny (Sichuanese). Official SeedTTS-Eval metrics report WER and SIM per voice, e.g., Cherry's Chinese WER of 1.209.

## Practical use

Includes a complete dashscope SDK code example for speech synthesis and audio download, useful for generating speech for Chinese, English and dialect text; SeedTTS-Eval metrics allow comparing accuracy and similarity across voices.

## Evidence and limitations

Naturalness claims rest on officially reported benchmark metrics, not subjective listening tests; the dialect and voice lineup reflects the blog's release time, with more languages not yet available then.

[Source](https://qwenlm.github.io/blog/qwen-tts)
