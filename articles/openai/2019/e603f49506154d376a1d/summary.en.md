---
article_id: e603f49506154d376a1d
source_content_hash: e276aacf382dab35c887750fae325fa0203d2f94dbbdd02fbf36b3789fe68bd3
source_summary_hash: 0890f7f640238fd2c6d6bb70dc52049bf4241f9d82b3b3a1b78e24f9c3c1ee3e
generated_at: '2026-12-18T02:48:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: can generate 4-minute musical compositions with 10 different instruments
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:51+00:00'
  input_hash: 17398b0398b0c277c24cb7d1f14628e9481e4de058db053496be0a16c4f243f5
---

# MuseNet

MuseNet is a Sparse Transformer (72 layers, 24 attention heads, 4096-token context) using GPT-2-style unsupervised next-token prediction to learn harmony, rhythm, and style from hundreds of thousands of MIDI files. It can generate pieces up to 4 minutes long with 10 instruments, blending styles from country to Mozart and the Beatles. Training data came from ClassicalArchives, BitMidi donations, and the MAESTRO dataset, with augmentation via transposition, volume changes, and mixup, plus an inner critic to filter generated samples; at the time, a simple mode played pre-generated samples and an advanced mode let users interact directly with the model.

## Practical use

Useful for understanding long-context music generation with Sparse Transformers, including composer/instrument conditional tokens, MIDI encoding schemes (chordwise, byte pair encoding), embedding designs, and data augmentation techniques—applicable to music generation research or evaluating long-range structural ability.

## Evidence and limitations

Published in 2019, the model and online demo reflect that era and may not be accessible or functional today. Requested instruments are only soft preferences, uncommon style-instrument combinations (e.g., Chopin with bass and drums) generate poorly, and the post offers no reproducible evaluation data.

[Source](https://openai.com/index/musenet)
