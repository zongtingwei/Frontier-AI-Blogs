---
article_id: aa66573ad7b948517714
source_content_hash: d5f4bbdc0ce1c0ea29ee0a1d7c600940858714cd8c1f6199e69ac5070079ea85
source_summary_hash: 3a25f3c5d833d0141f58d38caa71cf20b22e10fde5c1d01bcc4f24dbee0d0d83
generated_at: '2026-11-16T11:12:30+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: we were able to apply the methodologies from WaveNet and TTS to recreate
  his former voice
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:30+00:00'
  input_hash: 89c196dc06c3bf30a651a9b7a5ed1bf90ff3f654645d7a77f4f988f9ac597fa9
---

# Using WaveNet Technology to Reconstruct the Original Voices of People with Speech Impairments

The blog describes DeepMind's collaboration with Google on Project Euphonia. Using about 30 minutes of high-quality recordings from Tim Shaw's NFL career, the team applied WaveNet and sample-efficient adaptive text-to-speech fine-tuning, then combined WaveRNN with Tacotron. After six months of development, the system read his letter to his younger self in his former voice, allowing him and his family to hear it again after years; this was an early proof of concept.

## Practical use

It illustrates an implementation path for personalized speech synthesis with limited data, spanning general pretraining, target-speaker fine-tuning, and more efficient synthesis, and provides a case study for assistive communication research.

## Evidence and limitations

The result came from a single case. The synthetic voice still lacked the expressiveness, quirks, and controllability of a real voice; no clinical communication improvement was reported, and it had not yet been integrated into speech-generation devices or made widely available.

[Source](https://deepmind.google/blog/using-wavenet-technology-to-reunite-speech-impaired-users-with-their-original-voices)
