---
article_id: c26c8d5a4e90c67829e9
source_content_hash: c8ffdbc4683779475588ae8b726495dffa81dc1136d182db00cf9180547a6140
source_summary_hash: 516ef142c5da0ddfdc306496b0d0c7ed586aa695ab086cc4b0d14286b1513e85
generated_at: '2026-11-16T11:07:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: trained on over 100,000 hours of data across more than 50 sign languages
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:26+00:00'
  input_hash: 096b01afeaf384b94362626a87bb864f59061af5161e2061c8a53029511523bc
---

# Putting Sign Language AI into Users' Hands: The SL2T Model

Google introduced a massively multilingual sign-language-to-text (SL2T) model, bringing sign language AI into consumer products for the first time: sign-to-text dictation in Gboard and Live Transcribe on Pixel 11, starting with American Sign Language (ASL) to English. The model was trained on over 100,000 hours of data across more than 50 sign languages (roughly a quarter in ASL), translating directly from pose landmark sequences to text and bypassing intermediate gloss annotations; for privacy, on-device MediaPipe Holistic extracts landmarks and the raw video is discarded. On the FLEURS-ASL benchmark, SL2T achieves a zero-shot score of 70 BLEURT, significantly higher than any previously reported score.

## Practical use

Accessibility product developers and sign language researchers can learn the end-to-end translation approach (landmark input, gloss-free translation, multilingual joint training), the privacy design, and the current state of benchmarks like FLEURS-ASL.

## Evidence and limitations

The product launch is limited to ASL-to-English on Pixel 11; high benchmark scores do not guarantee real-world usability, and the blog acknowledges remaining errors in rare signs, rapid fingerspelling (prey mistranslated as grey), passive constructions, and classifier depictions; more devices and languages will follow.

[Source](https://deepmind.google/blog/putting-sign-language-ai-into-users-hands)
