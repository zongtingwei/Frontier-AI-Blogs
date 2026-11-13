---
article_id: 3039e4df07aab690a6de
source_content_hash: 6f77e01cbc770fc06c64e72f4627db17faa8a696324b9e65c5bd9e36c562f622
source_summary_hash: ef94a3d266e04380964ecce439bf5f0c99c50aad0b0f9d62b6b7caa8aace83d6
generated_at: '2026-11-13T10:50:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Provided with genre, artist, and lyrics as input, Jukebox outputs a
  new music sample produced from scratch.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:07+00:00'
  input_hash: f9dcc57bda5ab35b7df3606a6338708e170f372adf4518040e6346f95c85133f
---

# Jukebox: Generating Music with Rudimentary Singing

Jukebox generates raw music audio, including rudimentary singing, conditioned on genre, artist, and lyrics. The model compresses audio with a three-level VQ-VAE, then autoregressively generates discrete codes and restores quality level by level, trained on 1.2 million songs. Weights, code, and a sample browsing tool were released at the time, while the authors noted outputs lack larger structure such as repeated choruses despite local coherence.

## Practical use

A concrete research case for hierarchical compressed generation of long audio, lyrics-audio alignment, and conditional control.

## Evidence and limitations

Outputs contain audible noise and full generation of one minute of audio takes about nine hours, unsuitable for interactive use at the time; training emphasized English lyrics and Western music, and interviewed musicians did not consider it immediately usable in their workflows.

[Source](https://openai.com/index/jukebox)
