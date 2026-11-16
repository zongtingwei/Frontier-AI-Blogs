---
article_id: ccb557a5988c76e2a324
source_content_hash: dd7ae89a248ba81c1260b1bdbe08d3fd36e647d2b9f68d1dd391e4243cd0c36a
source_summary_hash: 9b99556d3df30b62c1681d35c4289de85d04e8b9e793c4f6e7ab97b8cd034aa4
generated_at: '2026-11-16T08:45:32+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: supports 10 major languages, including Chinese, English, German, Italian,
  Portuguese, Spanish
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:43+00:00'
  input_hash: 17fad7ed4bce429acd98e70ed9e6c8b2bbe66f4c6a3fbacba4f69dccef99613a
---

# Qwen3-TTS Update: 49 Voices, 10 Languages, and 9 Dialects

The blog introduces the Qwen3-TTS-Flash text-to-speech model, offering over 49 high-quality voices spanning different genders, ages, regions, and character settings. It supports 10 languages (Chinese, English, German, Italian, Portuguese, Spanish, Japanese, Korean, French, Russian) and 9 dialects including Mandarin, Minnan, Wu, Cantonese, Sichuanese, Beijing, Nanjing, Tianjin, and Shaanxi dialects. The company reports that on the MiniMax TTS multilingual test set its average word error rate is lower than MiniMax, ElevenLabs, and GPT-4o-Audio-Preview, and that adaptive pacing and prosody based on input text have been improved.

## Practical use

Readers can use the DashScope SDK code examples in the article to call the qwen3-tts-flash-2025-11-27 model to generate audio, and try the official demo page to listen to each voice across languages and dialects to judge suitability for dubbing, customer service, and similar scenarios.

## Evidence and limitations

The WER comparison figures are company-reported results on a specific test set, without detailed evaluation tables or third-party verification. Actual synthesis quality must be judged by listening, and dialect quality may vary by voice and text type.

[Source](https://qwen.ai/blog?id=qwen3-tts-1128)
