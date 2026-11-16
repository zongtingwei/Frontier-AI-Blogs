---
article_id: 3bf04f2d072dc8fbb2d0
source_content_hash: 1cc5bf69c31bca76c22f1efba6feaf7c51261a7fb018832b9ca0d13258709241
source_summary_hash: 32111069ec3d256449dfdde6559c4a504a17dc2f82c1560e27d5f64099818dcd
generated_at: '2026-11-16T11:12:16+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: WaveNet changes this paradigm by directly modelling the raw waveform
  of the audio signal
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:16+00:00'
  input_hash: 6f926d37d9ee2fe2f91d2825fce1248c93300a1ab7065168a4d590216df01fe7
---

# WaveNet Directly Models Raw Audio Waveforms

The blog introduces WaveNet, which autoregressively generates raw waveforms one sample at a time and uses dilated convolutions to expand its receptive field exponentially with depth. Linguistic and phonetic features condition speech content, while speaker identity conditions the voice. In blind Mean Opinion Score testing on Google's TTS data, using more than 500 ratings across 100 test sentences, the official report says WaveNet narrowed the gap between the best existing systems and human speech by over 50% for both US English and Mandarin Chinese. It also demonstrated multiple voices and unconditional classical piano generation.

## Practical use

It is useful for understanding raw-waveform generation, conditional speech synthesis, dilated convolutions, subjective TTS evaluation, and multi-speaker modeling.

## Evidence and limitations

Results are limited to the datasets, languages, and subjective listening tests used at the time. Sample-by-sample generation is computationally expensive; without text conditioning it babbles invented word-like sounds, and the music samples do not establish controllable composition.

[Source](https://deepmind.google/blog/wavenet-a-generative-model-for-raw-audio)
