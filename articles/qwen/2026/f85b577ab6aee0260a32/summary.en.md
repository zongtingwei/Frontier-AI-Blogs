---
article_id: f85b577ab6aee0260a32
source_content_hash: 94bd34fccdbc99d2b870746f9a73de46468a52a7f43e170372850fa3c92874bd
source_summary_hash: bf25d0b458e13dc1012f49dd003f714c60ad7ec2b67407b1046f5e82c525f308
generated_at: '2026-11-16T07:19:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: average lagging (LAAL) drops from 2.8 seconds to 2.3 seconds
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:22+00:00'
  input_hash: ec4697742fe2f54ca3cbf459448db0c5653e84c20c5c3a2d49ba4c3df1f147df
---

# Qwen3.8-LiveTranslate: Names the speaker. Carries the meaning.

The blog introduces Qwen3.8-LiveTranslate, a real-time simultaneous interpretation model built on a Hybrid-MoE Thinker–Talker two-module design with an Interleave architecture that weaves audio and text into a single sequence for end-to-end interpretation. The company reports average lagging (LAAL) dropped from 2.8 seconds in the previous generation to 2.3 seconds, with audio/text input in 60 languages, text output in 60 languages, speech output in 29 languages, plus three new features: real-time speaker diarization, on-screen display of source text alongside the translation, and long-context-based disambiguation of references and terminology. On the 14-direction multi-speaker long-audio set Omnilingua-MSpeaker and the 70-direction FLEURS test set, it reportedly outperforms the previous generation and mainstream real-time interpretation systems.

## Practical use

Readers can learn the model's interpretation architecture (audio-text interleaved streams and cache reuse) and its three new features; the post ends with a complete DashScope WebSocket client example covering microphone capture, session configuration (diarization, hotwords, image-frame context), audio playback, and session teardown, ready to use for building real-time translation apps.

## Evidence and limitations

Performance figures (LAAL, FLEURS, and four-dimension Omnilingua-MSpeaker comparisons) are official self-reported results on specific test sets without independent third-party verification; diarization and voice-preservation quality depend on the scenario. Cross-session memory mentioned in the blog is only a future direction, not a released feature.

[Source](https://qwen.ai/blog?id=qwen3.8-livetranslate)
