---
article_id: a2ed360186eb7df7734b
source_content_hash: 6264f1c3a313d3b20b32b5f82c7c5846d28dfd0131b37c16285381dbff12a1b8
source_summary_hash: 533d12992256fcddb9f73148ee1eaa59b3d5df813d88d112108a634b279eb9fa
generated_at: '2026-11-16T11:11:56+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: the new, improved WaveNet model still generates a raw waveform but
  at speeds
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:56+00:00'
  input_hash: c2fb9a33e56b81acda5dac977e0a6c4479e6104b5bfd33c0a6231dc72b246540
---

# Updated WaveNet powers Google Assistant speech synthesis

DeepMind upgraded WaveNet from a computationally expensive research prototype generating raw audio waveforms into a model then used for US English and Japanese Google Assistant voices across platforms, running on Google's latest TPU cloud infrastructure. The new model was 1,000 times faster, generating one second of speech in 50 milliseconds, while increasing sampling from 16,000 to 24,000 samples per second and sample resolution from 8 to 16 bits. US English voice I received a MOS of 4.347 versus 4.667 for human speech, and multi-voice training enabled nuanced output voices with limited target-voice data.

## Practical use

It offers concrete engineering reference points for comparing text-to-speech architectures, real-time deployment metrics, sampling precision, and multi-voice training strategies.

## Evidence and limitations

Speed, quality, and MOS results were reported by the team without detailed listener samples, experimental design, or statistical intervals. The new model's research paper was still forthcoming, and results should not be generalized to other languages or products.

[Source](https://deepmind.google/blog/wavenet-launches-in-the-google-assistant)
