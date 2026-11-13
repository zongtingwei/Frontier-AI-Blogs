---
article_id: ef935fda21318cae55da
source_content_hash: d33959cb85daf6eabaacd1df44bfdfd2625a4b50eb501b545cb9ea3985764477
source_summary_hash: 07db6ea3a2470b69be16f64d645c18c62394613f1ebf2d4668bfdad5b23944c4
generated_at: '2026-11-13T10:56:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: developers can also instruct the text-to-speech model to speak in a
  specific way
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:10+00:00'
  input_hash: dde044e0faab36b1a0f81eda51de8ca168b65c35d90fd7a6c2834d946be10f35
---

# Introducing next-generation audio models in the API

The article announces gpt-4o-transcribe, gpt-4o-mini-transcribe, and gpt-4o-mini-tts, covering speech transcription and instruction-controllable speech synthesis. OpenAI reports lower word error rates than Whisper on benchmarks including FLEURS, with claimed improvements on accents, noise, and varying speech rates. It also describes audio training, distillation, and reinforcement learning methods, and a path for connecting voice agents via the Agents SDK.

## Practical use

Helps developers understand how to integrate transcription, text-based reasoning, and speech synthesis, and distinguish between transcription accuracy, voice expression control, and low-latency voice interaction needs.

## Evidence and limitations

The text gives no specific WER numbers or per-scenario error distributions, and benchmark advantages do not guarantee performance on all recordings. At the time, speech synthesis supported only preset voices, with custom voices an exploration program.

[Source](https://openai.com/index/introducing-our-next-generation-audio-models)
